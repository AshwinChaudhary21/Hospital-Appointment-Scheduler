class Doctor:
    def __init__(self, doctor_id, name, specialization, max_daily_patients):
        self.doctor_id = doctor_id
        self.name = name
        self.specialization = specialization
        self.max_daily_patients = max_daily_patients
        self.current_appointments = 0

    def to_dict(self):
        return {
            "doctor_id": self.doctor_id,
            "name": self.name,
            "specialization": self.specialization,
            "max_daily_patients": self.max_daily_patients,
            "current_appointments": self.current_appointments
        }