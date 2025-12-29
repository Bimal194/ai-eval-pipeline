
from dotenv import load_dotenv
load_dotenv()

import streamlit as st
import requests
import json

st.title("AI Agent Evaluation Pipeline")

API = "http://localhost:8000"

file = st.file_uploader("Upload Conversation JSON", type="json")
if file:
    data = json.load(file)
    st.json(data)

    if st.button("Ingest"):
        requests.post(f"{API}/ingest", json=data)
        st.success("Conversation ingested")

    if st.button("Evaluate"):
        cid = data["conversation_id"]
        r = requests.post(f"{API}/evaluate/{cid}")
        st.json(r.json())
