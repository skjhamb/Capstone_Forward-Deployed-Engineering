QUESTION_BANK = {
    "member_id":
        "Please provide a Member ID.",

    "diagnosis_code":
        "Please provide ICD-10 diagnosis code.",

    "procedure_code":
        "Please provide procedure code.",

    "provider_npi":
        "Please provide provider NPI.",

    "clinical_notes":
        "Please submit clinical documentation."
}

def generate_questions(missing_fields):

    return [
        QUESTION_BANK[field]
        for field in missing_fields
    ]