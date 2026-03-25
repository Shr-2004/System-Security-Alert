import streamlit as st
import time
import random

st.set_page_config(page_title="⚠️ System Alert", layout="centered")

# Styling (make it look scary 😈)
st.markdown("""
    <style>
    body {background-color: black; color: red;}
    .big-text {font-size:30px; font-weight:bold; color:red;}
    </style>
""", unsafe_allow_html=True)

st.title("⚠️ SYSTEM SECURITY ALERT ⚠️")

if st.button("🔍 Scan System"):
    progress = st.progress(0)

    messages = [
        "Scanning files...",
        "Accessing system32...",
        "Bypassing firewall...",
        "Injecting malware...",
        "Deleting files...",
        "Sending data to hacker..."
    ]

    text = st.empty()

    for i in range(100):
        progress.progress(i + 1)
        text.markdown(f"<p class='big-text'>{random.choice(messages)}</p>", unsafe_allow_html=True)
        time.sleep(0.05)

    st.error("💀 SYSTEM HACKED! All files deleted!")
    for i in range(5, 0, -1):
     st.warning(f"Deleting system in {i}...")
     time.sleep(1)

    time.sleep(2)

    st.success("😂 Relax! This is just a prank!")