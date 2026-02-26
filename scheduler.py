import json
import os

DATA_FILE = "data.json"


def load_data():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r") as f:
        return json.load(f)


def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)


def add_doctor(doctor):
    data = load_data()
    for d in data:
        if d["doctor_id"] == doctor["doctor_id"]:
            return False 
    data.append(doctor)
    save_data(data)
    return True


def get_all_doctors():
    return load_data()


def book_appointment(specialization):
    data = load_data()

    # Filter doctors by specialization
    filtered = [
        d for d in data
        if d["specialization"].lower() == specialization.lower()
        and d["current_appointments"] < d["max_daily_patients"]
    ]

    if not filtered:
        return None

    # Allocate doctor with fewest appointments
    doctor = min(filtered, key=lambda x: x["current_appointments"])
    doctor["current_appointments"] += 1

    save_data(data)
    return doctor