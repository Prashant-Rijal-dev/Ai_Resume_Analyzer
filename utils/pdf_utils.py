
# This is the function where the word's are extracted from pdf files.
#
from pypdf import PdfReader 

def extract_text_from_pdf(file_path: str) -> str:
    text = ""
    with open(file_path, "rb") as file:
        reader = PdfReader(file) 
        for page in reader.pages:
            extracted_text = page.extract_text()
            if extracted_text:
                text += extracted_text
    return text