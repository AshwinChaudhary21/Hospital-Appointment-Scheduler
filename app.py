import streamlit as st
from models import Doctor
from scheduler import add_doctor, get_all_doctors, book_appointment

st.set_page_config(page_title="Hospital Scheduler", layout="wide")

st.title("🏥 Hospital Appointment Scheduler")

menu = st.sidebar.selectbox(
    "Navigation",
    ["Add Doctor", "View Doctors", "Book Appointment"]
)

# ---------------- ADD DOCTOR ----------------
if menu == "Add Doctor":
    st.header("➕ Add Doctor")

    doctor_id = st.text_input("Doctor ID")
    name = st.text_input("Doctor Name")
    specialization = st.text_input("Specialization")
    max_patients = st.number_input("Max Daily Patients", min_value=1)

    if st.button("Add Doctor"):
        if doctor_id and name and specialization:
            doctor = Doctor(
                doctor_id,
                name,
                specialization,
                max_patients
            )

            success = add_doctor(doctor.to_dict())

            if success:
                st.success("Doctor added successfully!")
            else:
                st.error("Doctor ID already exists! Please use a unique ID.")
        else:
            st.error("Please fill all fields")

# ---------------- VIEW DOCTORS ----------------
elif menu == "View Doctors":
    st.header("👨‍⚕️ All Doctors")

    doctors = get_all_doctors()

    if doctors:
        st.dataframe(doctors, use_container_width=True)
    else:
        st.warning("No doctors available.")

# ---------------- BOOK APPOINTMENT ----------------
elif menu == "Book Appointment":
    st.header("📅 Book Appointment")

    doctors = get_all_doctors()

    if not doctors:
        st.warning("No doctors available.")
    else:
        # Create specialization -> doctor names mapping
        specialization_map = {}
        for d in doctors:
            spec = d["specialization"]
            if spec not in specialization_map:
                specialization_map[spec] = []
            specialization_map[spec].append(d["name"])

        # Show specialization dropdown
        selected_specialization = st.selectbox(
            "Select Specialization",
            list(specialization_map.keys())
        )

        # Show doctors under selected specialization
        st.subheader("Available Doctors:")
        for name in specialization_map[selected_specialization]:
            st.write(f"👨‍⚕️ {name}")

        if st.button("Book Appointment"):
            doctor = book_appointment(selected_specialization)

            if doctor:
                st.success(
                    f"Appointment booked with Dr. {doctor['name']} (ID: {doctor['doctor_id']})"
                )
                st.info(
                    f"Appointments: {doctor['current_appointments']} / {doctor['max_daily_patients']}"
                )
            else:
                st.error("All doctors under this specialization are full.")