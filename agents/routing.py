def route_case(case):

    specialty_drugs = [
        "Humira",
        "Skyrizi",
        "Stelara"
    ]

    drug = case.get("drug_name", "")

    if drug in specialty_drugs:
        return "SPECIALTY_TEAM"

    return "STANDARD_TEAM"