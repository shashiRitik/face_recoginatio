import os
import pickle
from deepface import DeepFace

DB_PATH = "database/employees"
OUTPUT = "database/employee_embeddings.pkl"

embeddings = []

for person in os.listdir(DB_PATH):
    person_dir = os.path.join(DB_PATH, person)
    if not os.path.isdir(person_dir):
        continue

    for img in os.listdir(person_dir):
        img_path = os.path.join(person_dir, img)

        rep = DeepFace.represent(
            img_path=img_path,
            model_name="Facenet512",
            detector_backend="retinaface",
            enforce_detection=False
        )

        embeddings.append({
            "name": person,
            "embedding": rep[0]["embedding"]
        })

with open(OUTPUT, "wb") as f:
    pickle.dump(embeddings, f)

print("✅ Employee embeddings created")
