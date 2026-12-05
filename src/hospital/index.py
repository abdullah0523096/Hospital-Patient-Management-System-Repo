import sys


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
    pass


def add_visitHistory():
    pass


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