# ClinAudit – AI-Based Medical Audit System

## Project Overview

ClinAudit is a web-based medical audit platform developed to assist doctors in analyzing chest X-ray images using Artificial Intelligence while maintaining an auditable clinical workflow through blockchain technology.

The system enables healthcare professionals to upload chest X-ray images, receive AI-based diagnostic predictions, maintain patient records, and securely log diagnosis information to the blockchain whenever blockchain connectivity is available.

The application follows a modular architecture consisting of:

- AI-powered chest X-ray prediction
- Flask REST API backend
- Professional doctor portal
- Blockchain logging module
- Patient record management


## Features

- AI-based Chest X-ray disease prediction
- Doctor Portal with professional dashboard
- Patient record management
- Blockchain diagnosis logging
- Clinical review checklist
- X-ray image preview
- Confidence score visualization
- REST API integration using Flask
- Error handling for blockchain connectivity
- Input validation for uploaded X-ray images


## Week 7 Enhancements

The following improvements were implemented during Week 7:

### Input Validation
- Patient consent validation before prediction.
- X-ray upload validation.
- Only JPG, JPEG and PNG image formats are accepted.
- Maximum upload size restricted to 5 MB.

### Blockchain Error Handling
- Prevented backend crashes caused by blockchain connection failures.
- Added graceful exception handling for blockchain logging.
- AI prediction continues even if blockchain is unavailable.
- User workflow remains uninterrupted during blockchain failures.

### Backend Improvements
- Improved API stability.
- Better exception handling.
- Cleaner response handling between frontend and backend.

## Technologies Used

### Frontend
- HTML5
- CSS3
- JavaScript

### Backend
- Python
- Flask

### AI & Machine Learning
- TensorFlow / Keras
- NumPy
- OpenCV
- Pillow

### Blockchain
- Solidity
- Web3.py
- MetaMask
- Sepolia Testnet

### Development Tools
- Visual Studio Code
- Git


## Project Structure

```
ClinAudit/
│
├── ClinAudit-Backend/
│   ├── app.py
│   ├── routes.py
│   ├── predict.py
│   ├── blockchain.py
│   ├── model/
│   ├── uploads/
│   └── contracts/
│
├── Frontend/
│   ├── doctor.html
│   ├── dashboard.html
│   ├── patient.html
│   └── assets/
│
└── README.md
```


## Installation

1. Clone the repository.
2. Create a Python virtual environment.
3. Install the required dependencies.
4. Run the Flask backend.
5. Open the frontend in a web browser.

## Usage

1. Open the Doctor Portal.
2. Upload a chest X-ray image.
3. Confirm patient consent.
4. Click **Predict Diagnosis**.
5. Review the AI prediction.
6. If blockchain is available, the diagnosis is logged to the blockchain.
7. If blockchain is unavailable, the AI prediction continues without interruption.

## Known Limitations

- Blockchain logging depends on Sepolia network connectivity.
- If blockchain connectivity is unavailable, diagnosis logging is skipped while AI prediction continues normally.
- Only chest X-ray images in JPG, JPEG and PNG formats are supported.

## Future Enhancements

- Real-time blockchain monitoring.
- Enhanced doctor authentication.
- Support for additional medical imaging datasets.
- Integration with hospital management systems.
- Performance optimization for AI inference.

## Author

Developed as part of the Summer Internship Project (Week 7) focusing on improving system reliability, validation mechanisms, and blockchain error handling.


