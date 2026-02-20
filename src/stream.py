import cv2
import json

def get_camera():
    with open("config/camera.json") as f:
        data = json.load(f)

    cap = cv2.VideoCapture(data["rtsp_url"])
    return cap
