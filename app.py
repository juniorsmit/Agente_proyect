from agent_graph import build_graph
from pdf_generator import export_pdf
from PyPDF2 import PdfReader
from PyPDF2.errors import EmptyFileError


input_paths = [
    "test/sample_docs/notes.txt",
    "test/sample_docs/dataset.csv"
]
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
input_paths = ["test/sample_docs/notes.txt"]
def main():
    # Documentos de prueba (ajusta las rutas según tus archivos)
    input_paths = [
        "test/sample_docs/paper_example.pdf",
        "test/sample_docs/report_admin.docx",
        "test/sample_docs/notes.txt",
        "test/sample_docs/dataset.csv"
    ]

    # Título del reporte
    report_title = "Reporte consolidado desde app.py"

    # Construir grafo
    app = build_graph()

    # Estado inicial
    state = {"input_paths": input_paths, "report_title": report_title}

    # Ejecutar grafo
    result = app.invoke(state)

    # Exportar PDF final
    export_pdf(result["payload"], output_path="outputs/consolidated.pdf")

    print("✅ Flujo completo ejecutado. Revisa outputs/consolidated.pdf")

if __name__ == "__main__":
    main()