# Face Detection and Blurring with Mediapipe and OpenCV

This project captures video from an IP camera stream and applies face detection using Mediapipe. Detected faces are blurred in real-time to anonymize them.

## Features

- Connects to an IP camera video stream (e.g., from IP Webcam app)
- Detects faces in each video frame using Mediapipe Face Detection
- Applies Gaussian blur to detected faces
- Displays the processed video with blurred faces
- Press 'q' to quit the application

## Requirements

- Python 3.7+
- OpenCV (`opencv-python`)
- Mediapipe

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/asma1104hchr/ip-camera-face-blur.git
   cd ip-camera-face-blur

    (Optional) Create and activate a virtual environment:

python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows

Install dependencies:

    pip install opencv-python mediapipe

Usage

    Make sure your IP camera is streaming and update the url variable in the script with your IP camera URL.

    Run the script:

    python your_script_name.py

    Press q to exit the window.

Notes

    The current script uses a fixed camera URL: http://192.168.1.3:8080/video. Change this according to your IP camera.

    The blur kernel size (51, 51) and sigma 30 can be adjusted for stronger or lighter blur effects.

License

This project is licensed under the MIT License.


---
HAICHOUR Asma