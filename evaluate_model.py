import numpy as np
import pandas as pd
import pydicom
import tensorflow as tf
import os

from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    roc_auc_score,
    classification_report,
    
)

MODEL = tf.keras.models.load_model("model/model.keras")

IMAGE_FOLDER = "../rsna-pneumonia-detection-challenge/stage_2_train_images"

LABEL_FILE = "../rsna-pneumonia-detection-challenge/stage_2_train_labels.csv"

labels_df = pd.read_csv(LABEL_FILE)

patient_labels = labels_df.groupby(
    "patientId"
)["Target"].max().reset_index()

#patient_labels = patient_labels.head(100)
patient_labels = patient_labels.sample(
    n=12000,
    random_state=42
)

images = []
labels = []

for _, row in patient_labels.iterrows():

    patient_id = row["patientId"]
    label = row["Target"]

    path = os.path.join(
        IMAGE_FOLDER,
        patient_id + ".dcm"
    )

    try:

        dicom = pydicom.dcmread(path)

        image = dicom.pixel_array

        image = tf.image.resize(
            np.expand_dims(image, axis=-1),
            (224,224)
        )

        image = image.numpy()

        image = image / np.max(image)

        image = np.repeat(
              
              
              image,
              3,
              axis=-1
        )

        image = image * 255.0

        image = tf.keras.applications.resnet.preprocess_input(image)

        images.append(image)

        labels.append(label)

    except:
        pass

X = np.array(images,dtype=np.float32)
y = np.array(labels)

_, X_test, _, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

predictions = MODEL.predict(X_test).ravel()

print(predictions.min())
print(predictions.max())
print(predictions.mean())

print("\nFirst 20 prediction probabilities:")
print(predictions[:20])

auc = roc_auc_score(y_test, predictions)

predicted_labels = (predictions >= 0.5).astype(int)

accuracy = accuracy_score(y_test, predicted_labels)

precision = precision_score(y_test, predicted_labels, zero_division=0)

recall = recall_score(y_test, predicted_labels, zero_division=0)

f1 = f1_score(y_test, predicted_labels, zero_division=0)

print("\nRESULTS")
print("Accuracy :", accuracy)
print("Precision:", precision)
print("Recall   :", recall)
print("F1 Score :", f1)

cm = confusion_matrix(y_test, predicted_labels)

tn, fp, fn, tp = cm.ravel()

specificity = tn / (tn + fp)
sensitivity = tp / (tp + fn)

print("\nConfusion Matrix")
print(cm)

print("\nClassification Report")
print(classification_report(y_test, predicted_labels))

print("AUC :", auc)
print("Sensitivity :", sensitivity)
print("Specificity :", specificity)