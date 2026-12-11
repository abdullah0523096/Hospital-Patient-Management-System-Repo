import sys
from Models import Patient, Visit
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
    pass

def add_patient():
    pass

def remove_patient():
    pass


def update_patient():
    x = input("Enter Patient ID: ")
   filename = x + ".json"

   import os

   if os.path.exists(filename):

       with open(filename, 'r') as file:
           patient = json.load(file)

       print(patient)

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
               patient["fallname"] = new_name

       elif h == "2":
           new_age = int(input("Enter new age: "))
           if new_age>0:
               patient["age"] = int(new_age)
           else:
               print("Invalid age!")

       elif h == "3":
           patient["phone"] = input("Enter new phone: ")

       elif h == "4":
           new_email = input("Enter new email: ")
           patient["email"] = new_email

       elif h == "5":
           patient["address"] = input("Enter new address: ")

       elif h == "6":
           patient["health_state"] = input("Enter new health state: ")

       else:
           print("Invalid choice!")

       if h in ["1", "2", "3", "4", "5", "6"]:
           with open(filename, 'w') as file:
               json.dump(patient, file, indent=4)

           print("Patient updated successfully!")

   else:
       print("Patient not found!")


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
