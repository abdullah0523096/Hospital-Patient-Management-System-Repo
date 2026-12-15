import sys
import json
import os
import json
import os
from Models import Patient, Visit

DATA_FILE = os.path.join(os.path.dirname(__file__), "data.json")


DATA_FILE = os.path.join(os.path.dirname(__file__), "data.json")

visits = []
patients = []


def display_menu():
    print("(1)View Patients Records")
    print("(2)Add Patient")
    print("(3)Remove Patient")
    print("(4)Update Patient Information")
    print("(5)View Patient Visit History")
    print("(6)Add a Visit History")
    print("(7)Save Records")
    print("(8)Load Records")
    print("(9)Exit the program")

def view_patients(): 

    while True:
        print("\n========== VIEW PATIENTS ==========")
        print("1. View all patients")
        print("2. Search for a patient")
        print("0. Back to main menu")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            if not patients:
                print("\nNo patients found.")
                continue

            print("\n========== ALL PATIENTS ==========")

            results = patients

        elif choice == "2":
            if not patients:
                print("\nNo patients found.")
                continue

            search_name = input("\nEnter patient name: ").strip().lower()

            if not search_name:
                print("\nPlease enter a name.")
                continue

            results = [
                patient for patient in patients
                if search_name in patient.patientName.lower()
            ]

            if not results:
                print("\nNo matching patient found.")
                continue

            print("\n========== SEARCH RESULTS ==========")

        elif choice == "0":
            print("\nReturning to main menu...")
            break

        else:
            print("\nInvalid choice! Try again.")
            continue

        for patient in results:
            print("------------------------------")
            print(f"ID                : {patient.patientId}")
            print(f"Name              : {patient.patientName}")
            print(f"Email             : {patient.email}")
            print(f"Age               : {patient.age}")
            print(f"Gender            : {patient.gender}")
            print(f"Address           : {patient.address}")
            print(f"Phone             : {patient.phoneNumber}")
            print(f"Emergency Contact : {patient.emergencyContact}")
            print(f"Status            : {patient.healthStatus}")

        print("------------------------------")
            


def add_patient():
    print("\n========== ADD PATIENT ==========")

    name = input("Enter patient name: ").strip()

    while not name:
        print("Name cannot be empty.")
        name = input("Enter patient name: ").strip()

    age = input("Enter patient age: ").strip()

    while not age.isdecimal() or not 0 < int(age) < 120:
        print("Invalid age.")
        age = input("Enter patient age: ").strip()

    age = int(age)

    gender = input("Enter gender: ").strip()

    while not gender:
        print("Gender cannot be empty.")
        gender = input("Enter gender: ").strip()

    phone = input("Enter phone number: ").strip()

    while not phone.isdecimal():
        print("Invalid phone number.")
        phone = input("Enter phone number: ").strip()

    emergency = input("Enter emergency contact: ").strip()

    while not emergency.isdecimal():
        print("Invalid emergency contact.")
        emergency = input("Enter emergency contact: ").strip()

    email = input("Enter email: ").strip()

    while email.count("@") != 1 or not email.split("@")[0] or "." not in email.split("@")[1] or " " in email:
        print("Invalid email address.")
        email = input("Enter email: ").strip()

    address = input("Enter address: ").strip()

    while not address:
        print("Address cannot be empty.")
        address = input("Enter address: ").strip()

    health_status = input("Enter health status: ").strip()

    while not health_status:
        print("Health status cannot be empty.")
        health_status = input("Enter health status: ").strip()

    patient = Patient(
        name,
        phone,
        emergency,
        email,
        age,
        address,
        health_status,
        gender
    )

    patients.append(patient)

    print("\nPatient added successfully!")
    print("Patient name:", patient.patientName)
    print("Patient ID:", patient.patientId)


def remove_patient():
    patient_id = input("Enter Patient ID: ")

    if not patient_id.isdecimal():
        print("Invalid patient ID!")
        return

    patient_id = int(patient_id)

    for patient in patients:
        if patient.patientId == patient_id:

            print("Patient name:", patient.patientName)

            confirm = input("Are you sure you want to remove this patient? (y/n): ")

            if confirm != "y" and confirm != "Y":
                print("Removal cancelled.")
                return

            patients.remove(patient)

            remaining_visits = []

            for visit in visits:
                if visit.patientId != patient_id:
                    remaining_visits.append(visit)

            visits.clear()

            for visit in remaining_visits:
                visits.append(visit)

            print("Patient removed successfully!")
            return

    print("Patient not found!")


def update_patient():
    patient_id = input("Enter Patient ID: ")

    if not patient_id.isdecimal():
        print("Invalid patient ID!")
        return

    patient_id = int(patient_id)

    for patient in patients:
        if patient.patientId == patient_id:

            print("Patient name:", patient.patientName)

            print("\nWhat do you want to update?")
            print("1. Full Name")
            print("2. Age")
            print("3. Phone")
            print("4. Email")
            print("5. Address")
            print("6. Health State")

            choice = input("Enter your choice: ")

            if choice == "1":
                new_name = input("Enter new name: ")

                if new_name.strip():
                    patient.patientName = new_name
                else:
                    print("Invalid name!")
                    return

            elif choice == "2":
                new_age = input("Enter new age: ")

                if new_age.isdecimal() and 0 < int(new_age) < 120:
                    patient.age = int(new_age)
                else:
                    print("Invalid age!")
                    return

            elif choice == "3":
                patient.phoneNumber = input("Enter new phone: ")

            elif choice == "4":
                new_email = input("Enter new email: ")
                patient.email = new_email

            elif choice == "5":
                patient.address = input("Enter new address: ")

            elif choice == "6":
                patient.healthStatus = input("Enter new health state: ")

            else:
                print("Invalid choice!")
                return

            print("Patient updated successfully!")
            return

    print("Patient not found!")


def view_visit_history():
    patient_id = input("Enter patient ID: ")

    if not patient_id.isdecimal():
        print("Invalid patient ID.")
        return

    patient_id = int(patient_id)

    if patient_id <= 0:
        print("Invalid patient ID.")
        return

    patient_found = False

    for patient in patients:
        if patient.patientId == patient_id:
            patient_found = True
            print("Patient name:", patient.patientName)
            break

    if patient_found == False:
        print("Patient not found.")
        return

    visit_count = 0

    for visit in visits:
        if visit.patientId == patient_id:
            visit_count += 1

            print("--------------------")
            print("Visit number:", visit_count)
            print("Visit ID:", visit.visitId)
            print("Visitor name:", visit.visitorName)
            print("Date:", visit.visitDate)
            print("Reason:", visit.visitReason)
            print("Notes:", visit.visitNotes)

    if visit_count == 0:
        print("No visit history found.")
    else:
        print("--------------------")
        print("Total visits:", visit_count)


def add_visit():
    patient_id = input("Enter patient ID: ")

    if not patient_id.isdecimal():
        print("Invalid patient ID.")
        return

    patient_id = int(patient_id)

    if patient_id <= 0:
        print("Invalid patient ID.")
        return

    for patient in patients:
        if patient.patientId == patient_id:

            while True:
                date = input("Enter visit date (DD/MM/YYYY): ")

                if len(date) == 10:
                    if date[2] == "/" and date[5] == "/":
                        if date[:2].isdecimal() and date[3:5].isdecimal() and date[6:].isdecimal():

                            day = int(date[:2])
                            month = int(date[3:5])
                            year = int(date[6:])

                            if 1 <= day <= 31 and 1 <= month <= 12 and year > 0:
                                break

                print("Invalid date. Please try again.")

            reason = input("Enter visit reason: ")

            while reason.strip() == "":
                print("Reason cannot be empty.")
                reason = input("Enter visit reason: ")

            visitor_name = input("Enter visitor name: ")

            while visitor_name.strip() == "":
                print("Visitor name cannot be empty.")
                visitor_name = input("Enter visitor name: ")

            notes = input("Enter visit notes (optional): ")

            visit = Visit(patient_id, reason, visitor_name, date, notes)
            visits.append(visit)

            print("Visit added successfully!")
            return

    print("Patient not found.")


def save_records():
    try:
        data = {
            "patients": [],
            "visits": []
        }

        for p in patients:
            data["patients"].append(p.to_dict())

        for v in visits:
            data["visits"].append(v.to_dict())

        with open(DATA_FILE, "w") as file:
            json.dump(data, file, indent=4)

        print("Records saved successfully.")

    except OSError:
        print("Error saving records.")


def load_records():
    try:
        with open(DATA_FILE, "r") as file:
            data = json.load(file)

        loaded_patients = []
        loaded_visits = []

        for p in data["patients"]:
            patient = Patient(
                p["patientName"],
                p["phoneNumber"],
                p["emergencyContact"],
                p["email"],
                p["age"],
                p["address"],
                p["healthStatus"],
                p["gender"],
                p["patientId"]
            )

            loaded_patients.append(patient)

        for v in data["visits"]:
            visit = Visit(
                v["patientId"],
                v["visitReason"],
                v["visitorName"],
                v["visitDate"],
                v["visitNotes"],
                v["visitId"]
            )

            loaded_visits.append(visit)

        patients.clear()
        visits.clear()

        for p in loaded_patients:
            patients.append(p)

        for v in loaded_visits:
            visits.append(v)

        print("Records loaded successfully.")

    except FileNotFoundError:
        print("No saved records found.")

    except json.JSONDecodeError:
        print("Error: Invalid JSON file.")

    except (KeyError, TypeError):
        print("Error: Invalid record structure.")

    except OSError:
        print("Error loading records.")


def handle_choices():
    choice = input()

    match choice:
        case "1":
            view_patients()
        case "2":
            add_patient()
        case "3":
            remove_patient()
        case "4":
            update_patient()
        case "5":
            view_visit_history()
        case "6":
            add_visit()
        case "7":
            save_records()
        case "8":
            load_records()
        case "9":
            sys.exit()
        case _:
            print("Invalid options, Please try again.")


def main():
    load_records()

    while True:
        display_menu()
        handle_choices()
        
if __name__ == "__main__":
    main()