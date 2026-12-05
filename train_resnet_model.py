import os
import numpy as np
import pandas as pd
import pydicom
import tensorflow as tf

from sklearn.model_selection import train_test_split
from sklearn.utils.class_weight import compute_class_weight
from tensorflow.keras.applications import ResNet50
from tensorflow.keras.applications.resnet50 import preprocess_input
from tensorflow.keras.layers import Dense, GlobalAveragePooling2D, Dropout, Input
from tensorflow.keras.models import Model

print("TensorFlow:", tf.__version__)

# -----------------------------
# Paths
# -----------------------------
IMAGE_FOLDER = "rsna-pneumonia-detection-challenge/stage_2_train_images"
LABEL_FILE = "rsna-pneumonia-detection-challenge/stage_2_train_labels.csv"

IMG_SIZE = 224
BATCH_SIZE = 16
SEED = 42

# -----------------------------
# Load Labels
# -----------------------------
labels_df = pd.read_csv(LABEL_FILE)

patient_labels = labels_df.groupby("patientId")["Target"].max().reset_index()

# Use more data if possible
patient_labels = patient_labels.sample(frac=1, random_state=SEED).reset_index(drop=True)

# Optional limit if RAM/time is low
patient_labels = patient_labels.head(12000)

print("Patients Selected:", len(patient_labels))
print(patient_labels["Target"].value_counts())

# -----------------------------
# Train / Validation / Test Split
# -----------------------------
train_df, temp_df = train_test_split(
    patient_labels,
    test_size=0.30,
    random_state=SEED,
    stratify=patient_labels["Target"]
)

val_df, test_df = train_test_split(
    temp_df,
    test_size=0.50,
    random_state=SEED,
    stratify=temp_df["Target"]
)

print("Train:", len(train_df))
print("Val  :", len(val_df))
print("Test :", len(test_df))

# -----------------------------
# DICOM Loader
# -----------------------------
def load_dicom_image(patient_id, label):
    patient_id = patient_id.numpy().decode("utf-8")
    image_path = os.path.join(IMAGE_FOLDER, patient_id + ".dcm")

    dicom = pydicom.dcmread(image_path)
    image = dicom.pixel_array.astype(np.float32)

    max_val = np.max(image)
    if max_val > 0:
        image = image / max_val

    image = np.expand_dims(image, axis=-1)
    image = tf.image.resize(image, (IMG_SIZE, IMG_SIZE))
    image = tf.repeat(image, repeats=3, axis=-1)

    image = image * 255.0
    image = preprocess_input(image)

    return image, np.float32(label)

def tf_load_dicom(patient_id, label):
    image, label = tf.py_function(
        load_dicom_image,
        inp=[patient_id, label],
        Tout=[tf.float32, tf.float32]
    )

    image.set_shape((IMG_SIZE, IMG_SIZE, 3))
    label.set_shape(())

    return image, label

# -----------------------------
# Data Augmentation
# -----------------------------
data_augmentation = tf.keras.Sequential([
    tf.keras.layers.RandomFlip("horizontal"),
    tf.keras.layers.RandomRotation(0.08),
    tf.keras.layers.RandomZoom(0.10),
    tf.keras.layers.RandomContrast(0.10),
], name="augmentation")

def augment(image, label):
    image = data_augmentation(image, training=True)
    return image, label

# -----------------------------
# Build tf.data Datasets
# -----------------------------
def make_dataset(df, training=False):
    patient_ids = df["patientId"].values.astype(str)
    labels = df["Target"].values.astype(np.float32)

    ds = tf.data.Dataset.from_tensor_slices((patient_ids, labels))
    ds = ds.map(tf_load_dicom, num_parallel_calls=tf.data.AUTOTUNE)

    if training:
        ds = ds.shuffle(2048, seed=SEED)
        ds = ds.map(augment, num_parallel_calls=tf.data.AUTOTUNE)

    ds = ds.batch(BATCH_SIZE)
    ds = ds.prefetch(tf.data.AUTOTUNE)

    return ds

train_ds = make_dataset(train_df, training=True)
val_ds = make_dataset(val_df, training=False)
test_ds = make_dataset(test_df, training=False)

# -----------------------------
# Class Weights
# -----------------------------
class_weights_array = compute_class_weight(
    class_weight="balanced",
    classes=np.array([0, 1]),
    y=train_df["Target"].values
)

class_weights = {
    0: class_weights_array[0],
    1: class_weights_array[1]
}

print("Class Weights:", class_weights)

# -----------------------------
# Model
# -----------------------------
base_model = ResNet50(
    weights="imagenet",
    include_top=False,
    input_shape=(IMG_SIZE, IMG_SIZE, 3)
)

base_model.trainable = False

inputs = Input(shape=(IMG_SIZE, IMG_SIZE, 3))
x = base_model(inputs, training=False)
x = GlobalAveragePooling2D()(x)
x = Dropout(0.4)(x)
x = Dense(256, activation="relu")(x)
x = Dropout(0.3)(x)
outputs = Dense(1, activation="sigmoid")(x)

model = Model(inputs, outputs)

model.compile(
    optimizer=tf.keras.optimizers.Adam(learning_rate=1e-3),
    loss="binary_crossentropy",
    metrics=[
        "accuracy",
        tf.keras.metrics.AUC(name="auc"),
        tf.keras.metrics.Precision(name="precision"),
        tf.keras.metrics.Recall(name="recall")
    ]
)

model.summary()

# -----------------------------
# Callbacks
# -----------------------------
callbacks = [
    tf.keras.callbacks.ModelCheckpoint(
        "best_resnet_pneumonia_model.keras",
        monitor="val_auc",
        mode="max",
        save_best_only=True,
        verbose=1
    ),
    tf.keras.callbacks.EarlyStopping(
        monitor="val_auc",
        mode="max",
        patience=5,
        restore_best_weights=True,
        verbose=1
    ),
    tf.keras.callbacks.ReduceLROnPlateau(
        monitor="val_auc",
        mode="max",
        factor=0.3,
        patience=2,
        min_lr=1e-7,
        verbose=1
    )
]

# -----------------------------
# Stage 1: Train Classifier Head
# -----------------------------
history_1 = model.fit(
    train_ds,
    validation_data=val_ds,
    epochs=10,
    class_weight=class_weights,
    callbacks=callbacks
)

# -----------------------------
# Stage 2: Fine Tune ResNet
# -----------------------------
base_model.trainable = True

for layer in base_model.layers[:-40]:
    layer.trainable = False

model.compile(
    optimizer=tf.keras.optimizers.Adam(learning_rate=1e-5),
    loss="binary_crossentropy",
    metrics=[
        "accuracy",
        tf.keras.metrics.AUC(name="auc"),
        tf.keras.metrics.Precision(name="precision"),
        tf.keras.metrics.Recall(name="recall")
    ]
)

history_2 = model.fit(
    train_ds,
    validation_data=val_ds,
    epochs=20,
    class_weight=class_weights,
    callbacks=callbacks
)

# -----------------------------
# Evaluate
# -----------------------------
print("\nValidation Evaluation:")
model.evaluate(val_ds)

print("\nTest Evaluation:")
model.evaluate(test_ds)

# -----------------------------
# Find Best Threshold on Validation Set
# -----------------------------
y_true = []
y_prob = []

for images, labels in val_ds:
    preds = model.predict(images, verbose=0).ravel()
    y_prob.extend(preds)
    y_true.extend(labels.numpy())

y_true = np.array(y_true)
y_prob = np.array(y_prob)

best_acc = 0
best_threshold = 0.5

for threshold in np.arange(0.1, 0.9, 0.01):
    y_pred = (y_prob >= threshold).astype(int)
    acc = np.mean(y_pred == y_true)

    if acc > best_acc:
        best_acc = acc
        best_threshold = threshold

print("\nBest Validation Accuracy:", best_acc)
print("Best Threshold:", best_threshold)

# -----------------------------
# Test Accuracy with Best Threshold
# -----------------------------
test_true = []
test_prob = []

for images, labels in test_ds:
    preds = model.predict(images, verbose=0).ravel()
    test_prob.extend(preds)
    test_true.extend(labels.numpy())

test_true = np.array(test_true)
test_prob = np.array(test_prob)

test_pred = (test_prob >= best_threshold).astype(int)
test_acc = np.mean(test_pred == test_true)

print("\nFinal Test Accuracy:", test_acc)

# -----------------------------
# Save Final Model
# -----------------------------
# Load the best checkpoint before saving
model = tf.keras.models.load_model("best_resnet_pneumonia_model.keras")

model.save("final_resnet_pneumonia_model.keras")

print("\nTraining Completed")