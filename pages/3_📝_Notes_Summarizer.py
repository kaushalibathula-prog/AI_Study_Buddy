import streamlit as st
import sys
import os

# 🔒 SESSION GUARD
is_logged_in = st.session_state.get("logged_in", False)
dev_bypass = st.sidebar.checkbox("🛠️ Dev Bypass Security", value=False)

if not is_logged_in and not dev_bypass:
    st.warning("🔒 Access Denied. Please navigate to the main login portal to sign in first.")
    st.stop()

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from utils.pdf_reader import extract_text_from_pdf
from models.summarizer import query_summarizer

st.title("📝 AI Revision Notes Summarizer")
st.write("Upload your lecture PDF format to generate high-yield study summaries via local LLMs.")

uploaded_file = st.file_uploader("Choose a lecture PDF file", type=["pdf"], key="pdf_uploader_key")

if uploaded_file is not None:
    st.success(f"File uploaded successfully: {uploaded_file.name}")
    
    # Run caching metrics to avoid processing document string binaries repeatedly
    if "current_file_name" not in st.session_state or st.session_state["current_file_name"] != uploaded_file.name:
        with st.spinner("Extracting text contents from PDF..."):
            raw_text = extract_text_from_pdf(uploaded_file)
            # Store corpus globally inside session memory
            st.session_state["extracted_pdf_corpus"] = raw_text
            st.session_state["current_file_name"] = uploaded_file.name
    else:
        raw_text = st.session_state["extracted_pdf_corpus"]
    
    if raw_text.startswith("Extraction Error"):
        st.error(raw_text)
    else:
        st.info(f"Successfully extracted {len(raw_text)} characters.")
        
        if st.button("✨ Generate AI Summary Notes"):
            with st.spinner("Executing local machine learning inference models... (May take a moment on CPU/GPU)"):
                ai_summary = query_summarizer(raw_text)
            
            st.markdown("### 📋 Generated High-Yield Notes")
            st.write(ai_summary)
            
            st.markdown("---")
            st.download_button(
                label="📥 Download Summary Notes as Text File",
                data=ai_summary,
                file_name=f"Summary_{uploaded_file.name.replace('.pdf', '')}.txt",
                mime="text/plain"
            )