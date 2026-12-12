import sys
from Models import Patient, Visit
import json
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
        try:
            with open("data.json", "r") as file:
                patients = json.load(file)

        except (FileNotFoundError, json.JSONDecodeError):
            patients = []
        print("\n========== VIEW PATIENTS ==========")
        print("1. View all patients")
        print("2. Search for a patient")
        print("0. Back to main menu")
        choice = input("\nEnter your choice: ")
        if choice == "1":
            if not patients:
                print("\nNo patients found.")
                continue
            print("\n========== ALL PATIENTS ==========")
            for patient in patients:
                print("------------------------------")
                print(f"ID      : {patient['patientId']}")
                print(f"Name    : {patient['patientName']}")
                print(f"Email    : {patient['email']}")
                print(f"Age     : {patient['age']}")
                print(f"Gender  : {patient['gender']}")
                print(f"Address  : {patient['address']}")
                print(f"Phone   : {patient['phoneNumber']}")
                print(f"Emergency Contact   : {patient['emergencyContanct']}")
                print(f"Status : {patient['healthStatus']}")
        elif choice == "2":
            search_name = input("\nEnter patient name: ").strip().lower()
            results = [
                patient for patient in patients
                if search_name in patient["patientName"].lower()
            ]
            if results:
                print("\n========== SEARCH RESULTS ==========")
                for patient in results:
                    print("------------------------------")
                    print(f"ID      : {patient['patientId']}")
                    print(f"Name    : {patient['patientName']}")
                    print(f"Email    : {patient['email']}")
                    print(f"Age     : {patient['age']}")
                    print(f"Gender  : {patient['gender']}")
                    print(f"Address  : {patient['address']}")
                    print(f"Phone   : {patient['phoneNumber']}")
                    print(f"Emergency Contact   : {patient['emergencyContanct']}")
                    print(f"Status : {patient['healthStatus']}")
            else:
                print("\nNo matching patient found.")
        elif choice == "0":
            print("\nReturning to main menu...")
            break
        else:
            print("\nInvalid choice! Try again.")

def add_patient():
    pass

def remove_patient():
    pass


def update_patient():
    pass


def view_visit_history():
    pass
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
        if patient.id == patient_id:
            patient_found = True
            print("Patient name:", patient.name)
            break

    if patient_found == False:
        print("Patient not found.")
        return

    visit_count = 0

    for visit in visits:
        if visit.patient_id == patient_id:
            visit_count += 1

            print("--------------------")
            print("Visit number:", visit_count)
            print("Date:", visit.date)
            print("Reason:", visit.reason)
            print("Notes:", visit.notes)

    if visit_count == 0:
        print("No visit history found.")
    else:
        print("--------------------")
        print("Total visits:", visit_count)

def add_visit():
    pass
    patient_id = input("Enter patient ID: ")

    if not patient_id.isdecimal():
        print("Invalid patient ID.")
        return

    patient_id = int(patient_id)

    if patient_id <= 0:
        print("Invalid patient ID.")
        return

    for patient in patients:
        if patient.id == patient_id:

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

            notes = input("Enter visit notes (optional): ")

            visit = Visit(patient_id, date, reason, notes)
            visits.append(visit)

            print("Visit added successfully!")
            return

    print("Patient not found.")

def save_records():
    pass
def load_records():
    pass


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
    while True:
        display_menu()
        handle_choices()
if __name__ == "__main__":
    main()