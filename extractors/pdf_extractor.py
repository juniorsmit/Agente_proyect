from PyPDF2 import PdfReader
from PyPDF2.errors import EmptyFileError

def extract_text_from_pdf(file_path: str) -> str:
    try:
        reader = PdfReader(file_path)
        text = ""
        for page in reader.pages:
            text += page.extract_text() or ""
        return text
    except EmptyFileError:
        print(f"⚠️ El archivo PDF '{file_path}' está vacío o corrupto.")
        return ""
    except Exception as e:
        print(f"⚠️ Error leyendo PDF '{file_path}': {e}")
        return ""