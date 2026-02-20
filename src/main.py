import cv2
import face_recognition
import os

print("📂 Loading dataset...")

DATASET_DIR = "dataset"
known_encodings = []
known_names = []

for name in os.listdir(DATASET_DIR):
    person_dir = os.path.join(DATASET_DIR, name)
    if not os.path.isdir(person_dir):
        continue

    for img_name in os.listdir(person_dir):
        img_path = os.path.join(person_dir, img_name)

        image = face_recognition.load_image_file(img_path)
        encs = face_recognition.face_encodings(image)

        if len(encs) > 0:
            known_encodings.append(encs[0])
            known_names.append(name)

print(f"✅ Loaded {len(known_encodings)} face encodings")

# 🎥 CAMERA INIT (🔥 VERY IMPORTANT)
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("❌ Camera not opened")
    exit()

print("🎥 Camera started... Press Q to exit")

process_this_frame = True

while True:
    ret, frame = cap.read()
    if not ret or frame is None:
        continue

    # ⚡ Speed boost
    small_frame = cv2.resize(frame, (0, 0), fx=0.25, fy=0.25)
    rgb_small = cv2.cvtColor(small_frame, cv2.COLOR_BGR2RGB)

    if process_this_frame:
        face_locations = face_recognition.face_locations(rgb_small, model="hog")
        face_encodings = face_recognition.face_encodings(rgb_small, face_locations)

        face_names = []

        for encoding in face_encodings:
            matches = face_recognition.compare_faces(
                known_encodings, encoding, tolerance=0.5
            )
            name = "Unknown"

            if True in matches:
                name = known_names[matches.index(True)]

            face_names.append(name)

    process_this_frame = not process_this_frame

    # 🔲 Draw boxes
    for (top, right, bottom, left), name in zip(face_locations, face_names):
        top *= 4
        right *= 4
        bottom *= 4
        left *= 4

        cv2.rectangle(frame, (left, top), (right, bottom), (0, 255, 0), 2)
        cv2.putText(
            frame, name,
            (left, top - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8, (0, 255, 0), 2
        )

    cv2.imshow("Face Recognition", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()