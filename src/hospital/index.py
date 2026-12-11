import sys

class Patient:
    def __init__(self, id, name, age, gender):
        self.id = id
        self.name = name
        self.age = age
        self.gender = gender


class Visit:
    def __init__(self, patient_id, date, reason, notes):
        self.patient_id = patient_id
        self.date = date
        self.reason = reason
        self.notes = notes


patients = []
visits = []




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
    print("Hello Ahmed!")


def add_patient():
    print("Hello Nezar!")


def remove_patient():
    pass


def update_patient():
    pass


def view_visitHistory():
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

def add_visitHistory():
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
    choice = int(input())
    match choice:
        case 1:
            view_patients()
        case 2:
            add_patient()
        case 3:
            remove_patient()
        case 4:
            update_patient()
        case 5:
            view_visitHistory()
        case 6:
            add_visitHistory()
        case 7:
            save_records()
        case 8:
            load_records()
        case 9:
            sys.exit()
        case _:
            print("Invalid options, Please try again.")

def main():
    while True:
        display_menu()
        handle_choices()
if __name__ == "__main__":
    main()