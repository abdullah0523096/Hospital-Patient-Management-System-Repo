"""
CET111 Phase 2 - Role 2: data checks for the hospital system.

The Patient and Visit classes live in Models.py. This file is the checking
layer in front of them: a role calls these functions before a Patient is
created or loaded, so bad data never reaches the record.

Field names match Models.py exactly:
    patientId, patientName, phoneNumber, emergencyContact,
    email, age, address, healthStatus, gender

Required fields are the four Role 2 agreed on. The other four are part of the
record but may be left blank, so they are cleaned, never rejected.

Age bounds follow the team's rule in update_patient (index.py on features):
    new_age.isdecimal() and 0 < int(new_age) < 120
so the accepted ages are 1 to 119 inclusive.
"""

from Models import Patient

REQUIRED_FIELDS = ["patientName", "phoneNumber", "age", "gender"]
OPTIONAL_FIELDS = ["emergencyContact", "email", "address", "healthStatus"]

MIN_AGE = 1
MAX_AGE = 119


def clean_text(value):
    """Return the value as trimmed text. None becomes an empty string."""
    if value is None:
        return ""
    return str(value).strip()


def validate_age(age):
    """Return age as an int. Raise ValueError if it is not a whole number in range."""
    if isinstance(age, bool):
        raise ValueError("Age must be a whole number, not True/False.")
    if isinstance(age, float):
        raise ValueError("Age must be a whole number, not a decimal.")
    if isinstance(age, int):
        value = age
    else:
        text = clean_text(age)
        if text == "":
            raise ValueError("Age is required.")
        if not text.isdecimal():
            raise ValueError("Age must be a whole number.")
        value = int(text)
    if value < MIN_AGE or value > MAX_AGE:
        raise ValueError(f"Age must be between {MIN_AGE} and {MAX_AGE}.")
    return value


def validate_required_fields(data):
    """Return the list of required fields that are missing or blank in a dict."""
    missing = []
    for field in REQUIRED_FIELDS:
        if clean_text(data.get(field)) == "":
            missing.append(field)
    return missing


def get_id(item):
    """Return the patientId of a Patient object or of a saved dict, as an int, or None."""
    if isinstance(item, dict):
        value = item.get("patientId")
    else:
        value = getattr(item, "patientId", None)
    if value is None:
        return None
    try:
        return int(str(value).strip())
    except (TypeError, ValueError):
        return None


def patient_exists(patients, patient_id):
    """True if patient_id is already used in patients (Patient objects or saved dicts)."""
    try:
        target = int(str(patient_id).strip())
    except (TypeError, ValueError):
        raise ValueError("Patient ID must be a whole number.")

    for patient in patients:
        if get_id(patient) == target:
            return True
    return False


def highest_id(patients):
    """Return the biggest patientId in the list, or 0 when there is none."""
    biggest = 0
    for patient in patients:
        value = get_id(patient)
        if value is not None and value > biggest:
            biggest = value
    return biggest
def validate_patient(data, patients=None):
    """Check a raw input dict and return a cleaned copy of it.

    Raises ValueError with a readable message when something is wrong.
    When data carries an explicit patientId, the ID is checked for duplicates
    against patients, so pass the current list to have duplicates rejected.
    """
    missing = validate_required_fields(data)
    if missing:
        raise ValueError("Missing required fields: " + ", ".join(missing))

    clean = dict(data)
    clean["patientName"] = clean_text(data.get("patientName"))
    clean["phoneNumber"] = clean_text(data.get("phoneNumber"))
    clean["age"] = validate_age(data.get("age"))
    clean["gender"] = clean_text(data.get("gender"))
    for field in OPTIONAL_FIELDS:
        clean[field] = clean_text(data.get(field))

    if clean_text(clean.get("patientId")) == "":
        clean.pop("patientId", None)
    else:
        try:
            clean["patientId"] = int(clean_text(clean["patientId"]))
        except (TypeError, ValueError):
            raise ValueError("Patient ID must be a whole number.")
        if clean["patientId"] <= 0:
            raise ValueError("Patient ID must be a positive number.")
        if patient_exists(patients or [], clean["patientId"]):
            raise ValueError(f"Patient ID {clean['patientId']} already exists.")

    return clean


def build_patient(data, patients=None):
    """Validate a raw input dict and return a ready Patient object.

    Without an explicit patientId, Models.py gives the next automatic ID. If
    that ID is already used in patients (for example after loading records
    saved as dicts), the counter is moved past the highest ID first.
    """
    patients = patients or []
    clean = validate_patient(data, patients)

    if clean.get("patientId") is not None:
        return Patient(
            clean["patientName"],
            clean["phoneNumber"],
            clean["emergencyContact"],
            clean["email"],
            clean["age"],
            clean["address"],
            clean["healthStatus"],
            clean["gender"],
            clean["patientId"],
        )

    patient = Patient(
        clean["patientName"],
        clean["phoneNumber"],
        clean["emergencyContact"],
        clean["email"],
        clean["age"],
        clean["address"],
        clean["healthStatus"],
        clean["gender"],
    )
    if patient_exists(patients, patient.patientId):
        Patient.patient_lastId = max(Patient.patient_lastId, highest_id(patients))
        patient = Patient(
            clean["patientName"],
            clean["phoneNumber"],
            clean["emergencyContact"],
            clean["email"],
            clean["age"],
            clean["address"],
            clean["healthStatus"],
            clean["gender"],
        )
    return patient
def duplicate_ids(records):
    """Return the IDs that appear more than once in a list of saved records."""
    seen = set()
    repeated = []
    for record in records:
        value = get_id(record)
        if value is None:
            continue
        if value in seen and value not in repeated:
            repeated.append(value)
        seen.add(value)
    return repeated


if __name__ == "__main__":
    sample = {
        "patientName": "  Mona Ali ",
        "phoneNumber": "0100 123 4567",
        "age": "31",
        "gender": "female",
        "address": "Tanta",
    }

    patient = build_patient(sample, [])
    print("built:", patient.to_dict())

    print("duplicate of 1 ->", patient_exists([patient], 1))
    print("duplicate of 9 ->", patient_exists([patient], 9))

    print("lowest accepted age:", validate_age("1"))
    print("highest accepted age:", validate_age("119"))

    for bad_age in ("abc", "", 0, 120, 25.5, True, None):
        try:
            validate_age(bad_age)
            print("NOT REJECTED:", repr(bad_age))
        except ValueError as error:
            print("rejected age", repr(bad_age), "->", error)

    broken = [
        {"patientName": "", "phoneNumber": "0100", "age": "20", "gender": "Male"},
        {"patientName": "Omar", "phoneNumber": "", "age": "20", "gender": "Male"},
        {"patientName": "Omar", "phoneNumber": "0100", "age": "20", "gender": ""},
        dict(sample, patientId=1),
    ]
    for case in broken:
        try:
            validate_patient(case, [patient])
            print("NOT REJECTED:", case)
        except ValueError as error:
            print("rejected ->", error)