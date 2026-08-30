def generate_questions(missing):

    questions = []

    if "diagnosis_code" in missing:

        questions.append(
            "Please provide the diagnosis code."
        )

    if "provider_id" in missing:

        questions.append(
            "Please provide the provider ID."
        )

    if "clinical_notes" in missing:

        questions.append(
            "Please upload supporting clinical notes."
        )

    return questions