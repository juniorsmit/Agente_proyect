from docx import Document
from docx.opc.exceptions import PackageNotFoundError

def extract_text_from_docx(file_path: str) -> str:
    try:
        doc = Document(file_path)
        text = "\n".join([para.text for para in doc.paragraphs])
        return text
    except PackageNotFoundError:
        print(f"⚠️ El archivo DOCX '{file_path}' no existe o está corrupto.")
        return ""
    except Exception as e:
        print(f"⚠️ Error leyendo DOCX '{file_path}': {e}")
        return ""