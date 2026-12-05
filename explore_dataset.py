import os
import pandas as pd
import pydicom
import matplotlib.pyplot as plt
import cv2
import numpy as np

# Dataset paths
image_folder = "rsna-pneumonia-detection-challenge/stage_2_train_images"
labels_path = "rsna-pneumonia-detection-challenge/stage_2_train_labels.csv"

# Load labels
labels_df = pd.read_csv(labels_path)

# Remove duplicate entries
unique_patients = labels_df.drop_duplicates(subset=['patientId'])

# Select one pneumonia patient
patient = unique_patients[unique_patients['Target'] == 1].iloc[0]

# Create image path
image_path = os.path.join(
    image_folder,
    patient['patientId'] + ".dcm"
)

# Read DICOM file
dicom = pydicom.dcmread(image_path)

# Extract image
image = dicom.pixel_array

print("Original Shape:", image.shape)

# Resize image
resized_image = cv2.resize(image, (256, 256))

print("Resized Shape:", resized_image.shape)

# Normalize image
normalized_image = resized_image / 255.0

print("Pixel Range:")
print("Min:", normalized_image.min())
print("Max:", normalized_image.max())

# Display images
fig, axes = plt.subplots(1, 2, figsize=(10, 5))

axes[0].imshow(image, cmap='gray')
axes[0].set_title("Original Image")
axes[0].axis('off')

axes[1].imshow(normalized_image, cmap='gray')
axes[1].set_title("Processed Image")
axes[1].axis('off')

plt.tight_layout()
plt.show()