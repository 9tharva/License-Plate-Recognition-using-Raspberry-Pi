# license_plate_recognition.py
# --------------------------------------------
# Project: License Plate Recognition using Raspberry Pi
# Tools: OpenCV + Tesseract OCR
# --------------------------------------------

import cv2
import pytesseract
import numpy as np

# (Optional) Specify Tesseract path on Windows:
# pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# Initialize camera (0 = default webcam / Pi Camera)
cap = cv2.VideoCapture(0)

print("[INFO] Press 's' to capture an image and detect license plate.")
print("[INFO] Press 'q' to quit.")

while True:
    ret, frame = cap.read()
    if not ret:
        print("[ERROR] Failed to access camera.")
        break

    # Display live video feed
    cv2.imshow("Live Feed", frame)

    key = cv2.waitKey(1) & 0xFF
    if key == ord('s'):
        # Save captured frame
        cv2.imwrite("captured_image.jpg", frame)
        print("[INFO] Image captured.")
        
        # Convert to grayscale
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        
        # Noise reduction and edge detection
        gray = cv2.bilateralFilter(gray, 11, 17, 17)
        edged = cv2.Canny(gray, 30, 200)

        # Find contours
        cnts, _ = cv2.findContours(edged.copy(), cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
        cnts = sorted(cnts, key=cv2.contourArea, reverse=True)[:10]
        screenCnt = None

        # Find rectangular contour (possible plate)
        for c in cnts:
            peri = cv2.arcLength(c, True)
            approx = cv2.approxPolyDP(c, 0.018 * peri, True)
            if len(approx) == 4:
                screenCnt = approx
                break

        if screenCnt is None:
            print("[INFO] No license plate detected.")
        else:
            mask = np.zeros(gray.shape, np.uint8)
            new_image = cv2.drawContours(mask, [screenCnt], 0, 255, -1)
            new_image = cv2.bitwise_and(frame, frame, mask=mask)

            (x, y) = np.where(mask == 255)
            (topx, topy) = (np.min(x), np.min(y))
            (bottomx, bottomy) = (np.max(x), np.max(y))
            cropped = gray[topx:bottomx + 1, topy:bottomy + 1]

            # OCR recognition
            text = pytesseract.image_to_string(cropped, config='--psm 8')
            print(f"[RESULT] Detected License Plate: {text.strip()}")

            cv2.imshow("Detected Plate", cropped)

    elif key == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
