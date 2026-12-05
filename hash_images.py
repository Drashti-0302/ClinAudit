import os
import hashlib

IMAGE_FOLDER = "rsna-pneumonia-detection-challenge/stage_2_train_images"

files = os.listdir(IMAGE_FOLDER)

print("Total Images:", len(files))

for file in files[:5]:

    image_path = os.path.join(IMAGE_FOLDER, file)

    with open(image_path, "rb") as f:
        image_bytes = f.read()

    sha256_hash = hashlib.sha256(image_bytes).hexdigest()

    print("\nFile:", file)
    print("SHA-256 Hash:")
    print(sha256_hash)

print("\nHashing Completed")