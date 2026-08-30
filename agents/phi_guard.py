def mask_phi(case):

    mapping = {}

    masked = case.copy()

    fields = [
        "member_name",
        "member_id",
        "phone",
        "address"
    ]

    for field in fields:

        if field in masked:

            mapping[field] = masked[field]

            masked[field] = f"TOKEN_{field}"

    return masked, mapping