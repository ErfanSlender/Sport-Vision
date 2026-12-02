# Sport Vision

An exercise analysis
system using Python
YOLOv8 Pose and OpenCV

## Overview

Sport Vision detects human body keypoints,
calculates joint angles and counts exercise repetitions.

## Features

- Real-time pose detection
- Human body keypoint extraction
- Elbow angle calculation
- Left and right arm repetition counting
- Exercise feedback
- real-time webcam processing

## Technologies
- Python
- YOLOv8 Pose
- OpenCV
- NumPy

## Project Structure

SportVision-AI/
│
├── src/
│   ├── angle_calculator.py
│   ├── exercise_analyzer.py
│   ├── keypoints_extractor.py
│   ├── pose_detection.py
│   └── rep_counter.pu
│
├── requirements.txt
├── .gitignore
├── README.md
└── yolov8n-pose.pt

## Installation

pip install -r requirements.txt

## Run

python src/pose_detection.py