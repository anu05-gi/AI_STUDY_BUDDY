import PyPDF2

def extract_text():
    text = ""
    with open("uploads/syllabus.pdf", "rb") as file:
        reader = PyPDF2.PdfReader(file)
        for page in reader.pages:
            text += page.extract_text()
    return text
