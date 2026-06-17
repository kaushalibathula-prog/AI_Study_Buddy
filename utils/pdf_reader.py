from pypdf import PdfReader
import io

def extract_text_from_pdf(uploaded_file):
    """Parses a Streamlit uploaded file buffer and extracts clean text data."""
    try:
        # Convert raw byte stream into an in-memory file-like object
        pdf_file = io.BytesIO(uploaded_file.read())
        reader = PdfReader(pdf_file)
        
        extracted_text = ""
        for page in reader.pages:
            text = page.extract_text()
            if text:
                extracted_text += text + "\n"
                
        return extracted_text.strip()
    except Exception as e:
        return f"Extraction Error: {str(e)}"