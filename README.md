# Real-Time Face Detection with OpenCV

A lightweight Python application that uses OpenCV and a pre-trained Haar Cascade classifier to detect human faces in real time from a webcam feed.

## Features
* **Live Webcam Processing:** Captures real-time video frames directly from your default camera.
* **Grayscale Optimization:** Converts frames to grayscale to speed up detection.
* **Bounding Box Overlay:** Draws red bounding boxes around detected faces on screen.

## Project Structure
```text
├── face_detector.py                     # Main Python script for webcam face detection
├── haarcascade_frontalface_default.xml  # Pre-trained OpenCV Haar Cascade model
└── README.md                            # Project documentation
```

## Prerequisites
* Python 3.8 or higher
* A working webcam
* OpenCV (`opencv-contrib-python` for OpenCV 5+, or `opencv-python<5`)

## Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com/lanreabejoye/face-detector.git
   cd face-detector
   ```

2. **Create and activate a virtual environment (optional but recommended):**
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install the required package:**
   ```bash
   pip install opencv-contrib-python
   ```

## How It Works
1. Capture a frame from the default webcam.
2. Convert the frame to grayscale.
3. Run the pre-trained frontal face Haar cascade on it (scaleFactor=1.3, minNeighbors=6).
4. Draw a rectangle around each detected face and display the result.

## Tuning

| Parameter | Value | Effect of increasing it |
|---|---|---|
| `scaleFactor` | 1.3 | Faster, but may miss some faces |
| `minNeighbors` | 6 | Fewer false detections, but may miss some faces |

## Usage
1. Ensure `haarcascade_frontalface_default.xml` is in the same directory as `face_detector.py`.
2. Run the script:
   ```bash
   python face_detector.py
   ```
3. Press **`q`** on your keyboard at any time to close the webcam window and exit the program.

## Acknowledgments
* Face detection model provided by [OpenCV](https://github.com/opencv/opencv/blob/4.x/data/haarcascades/haarcascade_frontalface_default.xml) (`haarcascade_frontalface_default.xml`) under the Intel Open Source Computer Vision License.
