import os
import numpy as np
import pandas as pd
import pydicom
import tensorflow as tf

from sklearn.model_selection import train_test_split

print("TensorFlow Version:", tf.__version__)

# Dataset paths
IMAGE_FOLDER = "rsna-pneumonia-detection-challenge/stage_2_train_images"
LABEL_FILE = "rsna-pneumonia-detection-challenge/stage_2_train_labels.csv"

# Load labels
labels_df = pd.read_csv(LABEL_FILE)

print("\nCSV Loaded Successfully")
print(labels_df.head())

# Create patient-level labels
patient_labels = labels_df.groupby("patientId")["Target"].max().reset_index()

print("\nTotal Patients:", len(patient_labels))

# Use only first 100 patients initially
patient_labels = patient_labels.head(100)

print("Patients selected:", len(patient_labels))

images = []
labels = []

for index, row in patient_labels.iterrows():

    patient_id = row["patientId"]
    label = row["Target"]

    image_path = os.path.join(
        IMAGE_FOLDER,
        patient_id + ".dcm"
    )

    try:

        dicom = pydicom.dcmread(image_path)

        image = dicom.pixel_array

        image = tf.image.resize(
            np.expand_dims(image, axis=-1),
            (224, 224)
        )

        image = image.numpy()

        # Normalize safely
        if np.max(image) > 0:
            image = image / np.max(image)

        # Convert grayscale → RGB
        image = np.repeat(image, 3, axis=-1)

        images.append(image)
        labels.append(label)

        if (index + 1) % 20 == 0:
            print(f"Processed {index + 1} images")

    except Exception as e:
        print(f"Error loading {patient_id}: {e}")

X = np.array(images, dtype=np.float32)
y = np.array(labels)

print("\nDataset Created Successfully")
print("Images Shape:", X.shape)
print("Labels Shape:", y.shape)

# Train-Test Split
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

print("\nTrain Shape:", X_train.shape)
print("Test Shape:", X_test.shape)

print("\nData Preparation Completed")