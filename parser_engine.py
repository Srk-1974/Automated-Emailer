import pdfplumber
import docx
import io

def extract_text_from_pdf(pdf_file):
    """
    Extracts text from a PDF file using pdfplumber.
    Supports both file paths and BytesIO-like objects.
    """
    text = ""
    with pdfplumber.open(pdf_file) as pdf:
        for page in pdf.pages:
            text += page.extract_text() or ""
    return text

def extract_text_from_docx(docx_file):
    """
    Extracts text from a DOCX file using python-docx.
    Supports both file paths and BytesIO objects.
    """
    doc = docx.Document(docx_file)
    text = []
    for para in doc.paragraphs:
        text.append(para.text)
    return "\n".join(text)

def extract_text_from_txt(txt_file):
    """
    Extracts text from a TXT file.
    Supports both file paths and BytesIO objects.
    """
    if isinstance(txt_file, io.BytesIO):
        return txt_file.getvalue().decode("utf-8")
    with open(txt_file, "r", encoding="utf-8") as f:
        return f.read()

def get_text_from_any(file):
    """
    Automatically detects file extension and extracts text.
    Mainly for use in Streamlit uploader (BytesIO).
    """
    filename = file.name.lower()
    if filename.endswith(".pdf"):
        return extract_text_from_pdf(file)
    elif filename.endswith(".docx"):
        return extract_text_from_docx(file)
    elif filename.endswith(".txt"):
        return extract_text_from_txt(file)
    else:
        raise ValueError(f"Unsupported file format: {filename}")
