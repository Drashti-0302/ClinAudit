import os
import pandas as pd
import pydicom
import cv2
import numpy as np

# Dataset paths
image_folder = "rsna-pneumonia-detection-challenge/stage_2_train_images"
labels_path = "rsna-pneumonia-detection-challenge/stage_2_train_labels.csv"

# Load CSV
labels_df = pd.read_csv(labels_path)

# Remove duplicate patient entries
unique_patients = labels_df.drop_duplicates(subset=['patientId'])

# Arrays for images and labels
X = []
y = []

# Number of images to process
LIMIT = 100

print("Building dataset...\n")

for index, row in unique_patients.head(LIMIT).iterrows():

    patient_id = row['patientId']
    target = row['Target']

    image_path = os.path.join(
        image_folder,
        patient_id + ".dcm"
    )

    try:
        # Read DICOM
        dicom = pydicom.dcmread(image_path)

        # Extract image
        image = dicom.pixel_array

        # Resize image
        image = cv2.resize(image, (256, 256))

        # Normalize image
        image = image / 255.0

        # Add image and label
        X.append(image)
        y.append(target)

    except Exception as e:
        print(f"Error loading {patient_id}: {e}")

# Convert to numpy arrays
X = np.array(X)
y = np.array(y)

print("Dataset Created Successfully!\n")

print("Image Dataset Shape:", X.shape)
print("Label Dataset Shape:", y.shape)

print("\nFirst 10 Labels:")
print(y[:10])
