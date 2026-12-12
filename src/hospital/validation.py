"""
CET111 Phase 2 - Role 2: Data structure checks and validation.

The Patient and Visit classes already live in Models.py (merged to main).
This file adds the checking layer that sits in front of them, so every
other role validates the same way.

Patient fields in Models.py:
    patientId, patientName, phoneNumber, emergencyContact,
    email, age, address, healthStatus, gender
"""

REQUIRED_FIELDS = ["patientName", "phoneNumber", "age", "gender"]

MIN_AGE = 0
MAX_AGE = 120


def validate_age(age):
    """Return the age as an int, or raise ValueError with a clear message."""
    try:
        value = int(age)
    except (TypeError, ValueError):
        raise ValueError("Age must be a whole number.")
    if value < MIN_AGE or value > MAX_AGE:
        raise ValueError(f"Age must be between {MIN_AGE} and {MAX_AGE}.")
    return value


def validate_required_fields(data):
    """Return a list of required fields that are missing or blank."""
    missing = []
    for field in REQUIRED_FIELDS:
        value = data.get(field)
        if value is None or str(value).strip() == "":
            missing.append(field)
    return missing


def patient_exists(patients, patient_id):
    """True if a patient with this patientId is already in the list."""
    target = str(patient_id).strip()
    for patient in patients:
        if str(getattr(patient, "patientId", "")).strip() == target:
            return True
    return False


def validate_patient(data, patients):
    """Check a raw input dict and return a cleaned copy.

    Raises ValueError with a readable message when something is wrong.
    Call it before building a Patient, so the object is never created
    from bad data.
    """
    missing = validate_required_fields(data)
    if missing:
        raise ValueError("Missing required fields: " + ", ".join(missing))

    clean = dict(data)
    clean["age"] = validate_age(data["age"])
    clean["patientName"] = str(data["patientName"]).strip()
    clean["phoneNumber"] = str(data["phoneNumber"]).strip()

    return clean


if __name__ == "__main__":
    class FakePatient:
        def __init__(self, patient_id, name):
            self.patientId = patient_id
            self.patientName = name

    patients = [FakePatient(1, "Ali")]

    print("exists 1 ->", patient_exists(patients, 1))
    print("exists 7 ->", patient_exists(patients, 7))
    print("age 22   ->", validate_age("22"))

    for bad in ("abc", "", -3, 200):
        try:
            validate_age(bad)
        except ValueError as error:
            print("rejected age", repr(bad), "->", error)

    good = {
        "patientName": "  Mona  ",
        "phoneNumber": "01000000000",
        "age": "31",
        "gender": "female",
    }
    print("clean ->", validate_patient(good, patients))

    for broken in (
        {"patientName": "", "phoneNumber": "0100", "age": "20", "gender": "male"},
        {"patientName": "Omar", "phoneNumber": "0100", "age": "x", "gender": "male"},
    ):
        try:
            validate_patient(broken, patients)
        except ValueError as error:
            print("rejected patient ->", error)