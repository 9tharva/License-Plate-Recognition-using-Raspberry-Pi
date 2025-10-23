# License Plate Recognition using Raspberry Pi

Mini Project 1B (2023–24)  
Department of Electronics and Telecommunication Engineering  
Atharva College of Engineering

---

## Team Members

| Name | Class / Roll No. |
|------|-------------------|
| Atharva Hemant Chandratre | SE ET1 / 12 |
| Ayush Sunil Borse | SE ET1 / 11 |
| Harshad Ade | SE ET1 / 01 |
| Aryan R. K. | SE ET1 / — |

Mentor: Prof. Jyoti Mali  
Semester / Year: IV / SE / 2023–24  
Domain: Basic Electronics  

---

## Project Title

License Plate Recognition using Raspberry Pi

---

## Problem Statement

To develop an accurate, real-time license plate recognition system using Raspberry Pi, Pi Camera, and OpenCV for automatic vehicle identification.

---

## Objectives

- To correctly detect and isolate the license plate region from an image.  
- To extract and recognize individual characters using OCR (Tesseract).  
- To analyze performance using Mean Squared Error (MSE).  
- To provide a cost-effective solution for traffic monitoring and automation.

---

## Project Description

This system uses the Raspberry Pi and Pi Camera to automatically detect and read license plate numbers in real-time.  
It processes the captured image using OpenCV and recognizes characters using the Tesseract OCR library.  
The recognized plate number is then displayed on the screen or stored in a database for further use.

---

## Hardware and Software Requirements

| Category | Components |
|-----------|-------------|
| Hardware | Raspberry Pi (Model 3B/4), Pi Camera, Monitor, Power Supply |
| Software | Python 3, OpenCV, Tesseract OCR |
| Tools | Raspbian OS, Thonny IDE / VS Code |

---

## How the Code Works

| Step | Description |
|------|--------------|
| 1 | Captures a frame using Pi Camera or USB webcam. |
| 2 | Converts the image to grayscale and applies noise filtering. |
| 3 | Detects edges using Canny edge detection. |
| 4 | Finds contours that may represent a license plate. |
| 5 | Crops the detected region and applies Tesseract OCR to extract text. |
| 6 | Displays the detected plate and recognized text on the console. |

---

## Installation Instructions

Run the following commands on Raspberry Pi (Raspbian OS):

```bash
sudo apt update
sudo apt install python3-opencv python3-pip tesseract-ocr
pip install pytesseract numpy
```
If using a Pi Camera, enable it by running:
sudo raspi-config
→ Interface Options → Camera → Enable

---

## Block Diagram

Camera → Raspberry Pi → OpenCV Processing → OCR → Display Result

---

## Code Execution

Refer to the source code file:
src/license_plate_recognition.py

To run the project:
python3 src/license_plate_recognition.py

---

## Documentation

One Page Report (PDF): docs/One page report License plate-1.pdf

Project Setup Photo: docs/license_plate_photo.jpg

---

## Folder Structure

license-plate-recognition-raspberrypi/
├─ src/
│  └─ license_plate_recognition.py
├─ docs/
│  ├─ One page report License plate-1.pdf
│  └─ license_plate_photo.jpg
├─ LICENSE
└─ README.md

---

## Future Scope

Integration with IoT for cloud-based vehicle monitoring.

Automatic gate control using recognized plate data.

Android application for real-time vehicle tracking.

Implementation of deep learning (YOLO / CRNN) for improved accuracy.

---

## License

This project is licensed under the MIT License.
You are free to use, modify, and distribute this project for educational purposes.

---

## Institution

Atharva College of Engineering
Department of Electronics and Telecommunication Engineering
Mumbai University (Rev-2019 C Scheme)

Mentor: Prof. Jyoti Mali
Semester: IV / SE / 2023–24