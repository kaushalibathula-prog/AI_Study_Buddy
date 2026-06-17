import streamlit as st
import sys
import os

# 🔒 SESSION GUARD (With Developer Bypass)
is_logged_in = st.session_state.get("logged_in", False)
dev_bypass = st.sidebar.checkbox("🛠️ Dev Bypass Security", value=False)

if not is_logged_in and not dev_bypass:
    st.warning("🔒 Access Denied. Please navigate to the main login portal to sign in first.")
    st.stop()

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from models.chatbot import query_explainer

# Page Branding Setup
st.title("🧠 AI Quiz Generator (Vector RAG Mode)")
st.write("Enter a study topic below to generate a tailored multiple-choice challenge.")

# Retrieve text state memory from the summarizer session cache
cached_pdf_text = st.session_state.get("extracted_pdf_corpus", None)

if cached_pdf_text:
    st.success("📊 Vector Storage State: Active document text detected in memory buffer.")
else:
    st.info("💡 Tip: Upload a PDF file in the Notes Summarizer page first to enable contextual generation across your actual documents!")

# Form Layout Entry
topic = st.text_input("Enter study topic (e.g., 'Database Index' or 'Agile Scrum')", key="quiz_topic_input")

if st.button("🚀 Generate Local AI Quiz"):
    if topic.strip():
        with st.spinner("Executing similarity mapping vectors and running local LLM inference..."):
            
            # 🎯 Injecting the PDF context directly into the prompt to support standard function arguments
            if cached_pdf_text:
                refined_prompt = f"""
                You are an expert tutor. Using the provided text context below, generate exactly two multiple choice questions about "{topic}" with choices A, B, C, D and include the correct explanations.
                
                Context Reference Material:
                \"\"\"{cached_pdf_text[:4000]}\"\"\"
                """
            else:
                refined_prompt = f"Generate exactly two multiple choice questions about {topic} with choices A, B, C, D."
            
            # Call the backend cleanly with a single positional prompt argument
            ai_response = query_explainer(refined_prompt)
            
        st.markdown("### 📋 Your Local Evaluation Challenge")
        st.write(ai_response)
    else:
        st.warning("Please input a valid target subject metric sequence.")