# 🏥 Hospital Appointment Scheduler

A fully functional web-based Hospital Appointment Scheduler built using **Streamlit + SQLite**.  
This system ensures fair and efficient allocation of doctor appointments based on availability.


## 🎯 Objective

Develop and deploy an application that schedules doctor appointments fairly and efficiently by:

- Allocating doctors with the **fewest current appointments**
- Preventing overbooking
- Preventing duplicate doctor IDs
- Maintaining structured database storage using SQLite


## 🧠 Allocation Logic

When booking an appointment:

1. Filters doctors by selected specialization
2. Excludes doctors who have reached their maximum daily capacity
3. Allocates the doctor with the **minimum current appointments**
4. Rejects booking if all doctors are full


## 🗄️ Tech Stack

1. Python
2. Streamlit (Frontend + Backend UI)
3. SQLite (Database)

## Features
✅ Add Doctor
1. Doctor ID (Primary Key – No duplicates allowed)
2. Doctor Name
3. Specialization
4. Maximum Daily Patients

✅ View Doctors
1. Displays complete doctor list
2. Shows appointment count and availability

✅ Book Appointment
1. Specialization dropdown
2. Displays available doctors
3. Fair allocation logic
4. Rejects booking if full

✅ Error Handling
1. Duplicate doctor ID prevention
2. Invalid input handling
3. Booking rejection when full
