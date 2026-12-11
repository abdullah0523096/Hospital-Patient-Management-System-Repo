class Patient:
    patient_lastId = 0
    def to_dict(self):
        return vars(self).copy()
    def __init__(self,patient_name,phone_number,emergency_contact,email,age,address,health_status,gender,patient_id = None):
        if patient_id is None:
            Patient.patient_lastId+=1
            self.patientId = Patient.patient_lastId
        else:
            self.patientId = patient_id
            Patient.patient_lastId = max(self.patientId,Patient.patient_lastId)
        self.phoneNumber = phone_number
        self.patientName = patient_name
        self.emergencyContact = emergency_contact
        self.email = email
        self.age = age
        self.address = address
        self.healthStatus = health_status
        self.gender = gender

class Visit:
    visit_lastId = 0
    def to_dict(self):
        return vars(self).copy()
    def __init__(self,patient_id,visit_reason,visitor_name,visit_date,visit_notes,visit_id = None):
        if visit_id is None:
            Visit.visit_lastId +=1
            self.visitId = Visit.visit_lastId
        else:
            self.visitId = visit_id
            Visit.visit_lastId = max(Visit.visit_lastId,self.visitId)
        self.visitReason = visit_reason
        self.visitorName = visitor_name
        self.visitDate = visit_date
        self.patientId = patient_id
        self.visitNotes = visit_notes

