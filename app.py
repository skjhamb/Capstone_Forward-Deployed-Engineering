import pandas as pd
import streamlit as st

from agents.completeness_checker import detect_missing_fields
from agents.question_generator import generate_questions
from agents.router import route_case

st.title("Prior Authorization Intake Workflow Agent")

df = pd.read_csv("packets.csv")

packet_id = st.selectbox(
    "Select Packet",
    df["packet_id"]
)

packet = df[df["packet_id"] == packet_id].iloc[0]

missing_fields = detect_missing_fields(packet)

status = (
    "Incomplete"
    if missing_fields
    else "Complete"
)

questions = generate_questions(missing_fields)

route = route_case(packet, missing_fields)

st.subheader("Packet Status")
st.write(status)

st.subheader("Missing Fields")
st.write(missing_fields)

st.subheader("Follow-Up Questions")
st.write(questions)

st.subheader("Recommended Route")
st.write(route)

approval = st.radio(
    "Human Approval Required",
    ["Approve", "Reject"]
)

if st.button("Submit Decision"):

    st.success(
        f"Decision recorded: {approval}"
    )