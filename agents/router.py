def route_case(packet, missing_fields):

    if missing_fields:
        return "Provider Outreach Team"

    if packet["urgency"] == "Urgent":
        return "Expedited Review Team"

    if packet["requested_service"] == "Specialty Drug":
        return "Pharmacy PA Team"

    return "General PA Team"