import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

MODEL_PATH = os.path.join(BASE_DIR, "model", "model.keras")
LABEL_PATH = os.path.join(BASE_DIR, "model", "labels.txt")

UPLOAD_FOLDER = os.path.join(BASE_DIR, "uploads")

ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg"}

HOST = "0.0.0.0"
PORT = 5000
DEBUG = True