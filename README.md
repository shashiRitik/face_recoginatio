# Face Recognition System

A real-time face recognition system using OpenCV and Python.

## Project Structure

```
face_recognition_system/
├── database/           # Database of faces organized by category
│   ├── employees/      # Employee face database
│   └── students/       # Student face database
├── alerts/             # Alert logs and notifications
├── config/             # Configuration files
│   └── camera.json     # Camera settings
├── src/                # Source code
│   ├── stream.py       # Camera stream handling
│   ├── recognizer.py   # Face recognition logic
│   ├── logger.py       # Logging utilities
│   └── main.py         # Main application entry point
├── requirements.txt    # Python dependencies
└── README.md          # This file
```

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Add face images to database:
- Place employee photos in `database/employees/{emp_id}/`
- Place student photos in `database/students/{stu_id}/`

## Configuration

Edit `config/camera.json` to customize:
- Camera source
- Frame dimensions
- Frame rate
- Display options

## Usage

Run the main application:
```bash
python src/main.py
```

Press 'q' to exit the application.

## Features

- Real-time video stream capture
- Face detection using Haar Cascades
- Organized database structure
- Configurable camera settings
- Comprehensive logging

## Requirements

- Python 3.7+
- OpenCV 4.8+
- NumPy 1.24+
