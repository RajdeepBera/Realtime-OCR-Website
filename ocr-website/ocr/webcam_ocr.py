import pytesseract
import cv2

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

def webcam_to_text():
    cap = cv2.VideoCapture(0)

    extracted_text = ""
    frame_count = 0

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        frame_count += 1
        if frame_count % 20 == 0:
            extracted_text += pytesseract.image_to_string(frame)

        cv2.imshow("Live OCR - Press Q to stop", frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()
    return extracted_text
