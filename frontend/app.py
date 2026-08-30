import streamlit as st
import requests

st.title(
    "Prior Authorization Intake Agent"
)

member_name = st.text_input(
    "Member Name"
)

member_id = st.text_input(
    "Member ID"
)

provider_id = st.text_input(
    "Provider ID"
)

diagnosis_code = st.text_input(
    "Diagnosis Code"
)

drug_name = st.text_input(
    "Drug Name"
)

if st.button("Submit"):

    payload = {

        "member_name":
        member_name,

        "member_id":
        member_id,

        "provider_id":
        provider_id,

        "diagnosis_code":
        diagnosis_code,

        "drug_name":
        drug_name
    }

    response = requests.post(
        "http://localhost:8000/process",
        json=payload
    )

    st.json(response.json())