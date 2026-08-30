REQUIRED_FIELDS = [
    "diagnosis_code",
    "drug_name",
    "provider_id"
]


def check_completeness(case):

    missing = []

    for field in REQUIRED_FIELDS:

        if not case.get(field):

            missing.append(field)

    return missing
