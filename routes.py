
from blockchain import contract, w3



from flask import Blueprint
from flask import request
from flask import jsonify

import os
import json
from datetime import datetime

from config import UPLOAD_FOLDER

from utils import allowed_file
from utils import save_uploaded_file

from predict import predict_xray


api = Blueprint("api", __name__)

DATABASE_FILE = "database.json"


def load_database():
    if not os.path.exists(DATABASE_FILE):
        return []

    try:
        with open(DATABASE_FILE, "r") as file:
            return json.load(file)
    except:
        return []


def save_database(data):
    with open(DATABASE_FILE, "w") as file:
        json.dump(data, file, indent=4)


# --------------------------------------------------------
# AI Prediction API
# --------------------------------------------------------

@api.route("/predict", methods=["POST"])
def predict():

     if "file" not in request.files:
         return jsonify({"success": False, "message": "No X-ray uploaded"}), 400

     file = request.files["file"]

     if file.filename == "":
         return jsonify({"success": False, "message": "Please choose an image"}), 400

     if not allowed_file(file.filename):
         return jsonify({"success": False, "message": "Only JPG, JPEG and PNG allowed"}), 400

     os.makedirs(UPLOAD_FOLDER, exist_ok=True)

     filepath = save_uploaded_file(file, UPLOAD_FOLDER)

     try:

         result = predict_xray(filepath)

         print("\n========================")
         print("MODEL RESULT")
         print(result)
         print("========================\n")


         response = {
            
             "success": True,
             "diagnosis": result["prediction"],
             "prediction": result["prediction"],
             "confidence": float(result["confidence"])
     }

         print("\n========================")
         print("JSON SENT TO FRONTEND")
         print(response)
         print("========================\n")

         return jsonify(response)

     except Exception as e:
         import traceback
         traceback.print_exc()

         return jsonify({
            
             "success": False,
             "message": str(e)
         }), 500



# --------------------------------------------------------
# Blockchain Log API
# --------------------------------------------------------

@api.route("/blockchain/log", methods=["POST"])
def blockchain_log():

    payload = request.json

    try:
        database = load_database()

        # Interact with the smart contract
        account = w3.eth.accounts[0]

        tx_hash = contract.functions.logDiagnosis(
            payload["patientId"],
            payload["prediction"],
            int(payload["confidence"]),
            payload["doctorId"],
            payload["modelVersion"]
        ).transact({
            "from": account
        })

        receipt = w3.eth.wait_for_transaction_receipt(tx_hash)

        # Update the payload with blockchain information
        payload["transactionHash"] = receipt.transactionHash.hex()
        payload["blockchainStatus"] = "Verified"
        payload["network"] = "Ganache Local"
        payload["timestamp"] = datetime.now().isoformat()

        database.append(payload)
        save_database(database)

        return jsonify({
            "success": True,
            "transactionHash": receipt.transactionHash.hex(),
            "network": "Ganache Local"
        })

    except Exception as e:
        return jsonify({
            "success": False,
            "message": str(e)
        }), 500# --------------------------------------------------------
# Recent Records API
# --------------------------------------------------------

@api.route("/records/recent", methods=["GET"])
def recent_records():

    database = load_database()

    database = list(reversed(database))

    return jsonify(database[:20])