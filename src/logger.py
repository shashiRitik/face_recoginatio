from datetime import datetime

def log_event(person_type, identity):
    with open("logs.txt", "a") as f:
        f.write(f"{datetime.now()} | {person_type} | {identity}\n")
