import pytesseract
import cv2

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

def video_to_text(video_path):
    cap = cv2.VideoCapture(video_path)
    extracted_text = ""

    frame_count = 0
    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break

        frame_count += 1
        if frame_count % 20 == 0:
            extracted_text += pytesseract.image_to_string(frame)

    cap.release()
    return extracted_text
