from flask import Flask, render_template, request
import os

from ocr.image_ocr import image_to_text
from ocr.video_ocr import video_to_text
from ocr.webcam_ocr import webcam_to_text

app = Flask(__name__)
UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/image", methods=["POST"])
def image_ocr_route():
    file = request.files["image"]
    path = os.path.join(UPLOAD_FOLDER, file.filename)
    file.save(path)

    text = image_to_text(path)
    return render_template("index.html", result=text)

@app.route("/video", methods=["POST"])
def video_ocr_route():
    file = request.files["video"]
    path = os.path.join(UPLOAD_FOLDER, file.filename)
    file.save(path)

    text = video_to_text(path)
    return render_template("index.html", result=text)

@app.route("/webcam", methods=["POST"])
def webcam_ocr_route():
    text = webcam_to_text()
    return render_template("index.html", result=text)

if __name__ == "__main__":
    app.run(debug=True)
