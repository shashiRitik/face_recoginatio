import os
from deepface import DeepFace

# 🔥 ABSOLUTE PATH FIX
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, "dataset")

def recognize(face_img):
    try:
        # Face resize (Facenet requirement)
        face_img = cv2.resize(face_img, (160, 160))

        result = DeepFace.find(
            img_path=face_img,
            db_path=DB_PATH,
            model_name="Facenet",
            enforce_detection=False,
            detector_backend="skip",
            silent=True
        )

        if len(result) > 0 and len(result[0]) > 0:
            identity_path = result[0].iloc[0]["identity"]
            identity = os.path.basename(os.path.dirname(identity_path))
            distance = result[0].iloc[0]["distance"]
            return True, identity, distance

        return False, "Unknown", None

    except Exception as e:
        print(f"⚠️ Recognition error: {e}")
        return False, "Error", None