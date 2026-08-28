REQUIRED_FIELDS = [
    "member_id",
    "diagnosis_code",
    "procedure_code",
    "provider_npi",
    "clinical_notes"
]

def detect_missing_fields(packet):

    missing = []

    for field in REQUIRED_FIELDS:

        value = str(packet[field]).strip()

        if value == "" or value == "nan":
            missing.append(field)

    return missing