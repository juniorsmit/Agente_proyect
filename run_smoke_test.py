import os
from pathlib import Path
from extractors.pdf_extractor import extract_text_from_pdf
from extractors.docx_extractor import extract_text_from_docx
from extractors.txt_extractor import extract_text_from_txt
from extractors.csv_extractor import extract_text_from_csv
from extractors.xlsx_extractor import extract_text_from_xlsx

SAMPLE_DIR = Path("test/sample_docs")

def check_file(path: Path):
    if not path.exists():
        print(f"❌ Archivo no encontrado: {path}")
        return False

    ext = path.suffix.lower()
    try:
        if ext == ".pdf":
            text = extract_text_from_pdf(str(path))
        elif ext == ".docx":
            text = extract_text_from_docx(str(path))
        elif ext == ".txt":
            text = extract_text_from_txt(str(path))
        elif ext == ".csv":
            text = extract_text_from_csv(str(path))
        elif ext == ".xlsx":
            text = extract_text_from_xlsx(str(path))
        else:
            print(f"⚠️ Extensión no soportada: {path}")
            return False

        if not text.strip():
            print(f"⚠️ El archivo '{path.name}' está vacío o no se pudo extraer contenido.")
            return False
        else:
            print(f"✅ Archivo válido: {path.name} ({len(text)} caracteres extraídos)")
            return True

    except Exception as e:
        print(f"❌ Error procesando '{path.name}': {e}")
        return False


def main():
    print("=== Smoke Test de archivos de muestra ===")
    all_ok = True
    for file in SAMPLE_DIR.iterdir():
        if file.is_file():
            ok = check_file(file)
            if not ok:
                all_ok = False

    if all_ok:
        print("\n🎯 Todos los archivos están listos para el agente.")
    else:
        print("\n⚠️ Algunos archivos están vacíos, corruptos o faltan. Corrige antes de correr app.py.")


if __name__ == "__main__":
    main()