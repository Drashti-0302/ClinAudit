from tensorflow.keras.applications.resnet50 import preprocess_input

import numpy as np

from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image

from config import MODEL_PATH

# Load trained model
model = load_model(MODEL_PATH)

# Class labels
CLASS_NAMES = [
    "Normal",
    "Pneumonia"
]


def predict_xray(img_path):
    # Load image
    img = image.load_img(
        img_path,
        target_size=(224, 224)
    )

    # Convert image to array
    img = image.img_to_array(img)

    img = img * 255.0

    img = preprocess_input(img)

    img = np.expand_dims(img, axis=0)

    # Model prediction
    
    prediction = model.predict(img, verbose=0)

    print("\nRAW MODEL OUTPUT:")
    print(prediction)
    
    # Remove extra dimensions
    prediction = prediction.squeeze()

    # ----------------------------
    # Binary Classification Model
    # ----------------------------
    if np.ndim(prediction) == 0:

        probability = float(prediction)

        if probability >= 0.5:
            diagnosis = "Pneumonia"
            confidence = probability * 100
        else:
            diagnosis = "Normal"
            confidence = (1 - probability) * 100

    # ----------------------------
    # Multi-Class Classification
    # ----------------------------
    else:

        index = np.argmax(prediction)

        diagnosis = CLASS_NAMES[index]

        confidence = float(prediction[index]) * 100

    return {
        "prediction": diagnosis,
        "confidence": round(confidence, 2)
    }