# Hand Gesture Recognition

## Project Overview
Hand Gesture Recognition is a Python-based computer vision project that detects hand landmarks and counts raised fingers using a webcam.

## Technologies Used
- Python
- OpenCV
- MediaPipe
- Computer Vision

## Features
- Real-time hand detection.
- Detection of 21 hand landmarks.
- Finger counting from 0 to 5.
- Gesture identification.
- Live webcam feed.

## How It Works
1. The webcam captures live video.
2. OpenCV processes the video frames.
3. MediaPipe detects hand landmarks.
4. The program counts raised fingers.
5. The corresponding gesture name is displayed on the screen.

## Gesture Outputs

| Fingers | Gesture |
|---|---|
| 0 | Fist |
| 1 | One |
| 2 | Two |
| 3 | Three |
| 4 | Four |
| 5 | Five |

## Installation

Install the required libraries:

```bash
pip install opencv-python mediapipe
```

## Run the Project

```bash
python main.py
```

Press `q` to close the webcam window.

## Conclusion
This project demonstrates real-time hand tracking and basic gesture recognition using Python, OpenCV and MediaPipe.