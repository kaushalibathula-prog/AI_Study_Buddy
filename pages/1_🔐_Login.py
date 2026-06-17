import streamlit as st
import sys
import os

# Set up local system paths to handle parent folder database imports smoothly
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from database.db import verify_user

# Page Layout & Branding
st.set_page_config(page_title="Study Buddy Login", page_icon="🔐", layout="centered")

st.title("🔐 AI Study Buddy Portal")
st.write("Welcome back! Please sign in to access your dashboard, custom quiz generator, and note summarizer engines.")

# Form initialization container
with st.form("login_form"):
    username = st.text_input("Username / Email Address", placeholder="Enter your registered identifier...")
    password = st.text_input("Password", type="password", placeholder="Enter your secret key...")
    
    submit_button = st.form_submit_button(label="🔑 Secure Sign In")

# Processing Authentication Workflow on Button Click
if submit_button:
    if not username.strip() or not password.strip():
        st.warning("⚠️ Please fill in both the username and password fields.")
    else:
        with st.spinner("Verifying credentials against secure data records..."):
            is_valid_user = verify_user(username, password)
            
        if is_valid_user:
            # Turn on the global session state master keys
            st.session_state["logged_in"] = True
            st.session_state["username"] = username
            
            st.success(f"🎉 Welcome back, {username}! Authorization granted successfully.")
            st.balloons()
            
            st.info("👈 Use the left sidebar menu to navigate onto your unlocked **Quiz Generator** or **Notes Summarizer** pages!")
        else:
            st.error("❌ Invalid Username or Password. Please cross-check your credentials and try again.")

st.markdown("---")
st.caption("🔒 Secured Session Management Engine | Local Development Sandboxed Environment")