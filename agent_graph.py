from typing import TypedDict, Dict, Any, List
from pathlib import Path
from langgraph.graph import StateGraph, END

# --- Extractores ---
from extractors.pdf_extractor import extract_text_from_pdf
from extractors.docx_extractor import extract_text_from_docx
from extractors.txt_extractor import extract_text_from_txt
from extractors.csv_extractor import extract_text_from_csv
from extractors.xlsx_extractor import extract_text_from_xlsx

# --- Clasificadores y LLM ---
from classifiers import classify_document, choose_template
from llm import LC_SUMMARIZER, generate_bulleted_points

# --- Generador de PDF ---
from pdf_generator import export_pdf


# --- Utilidades base ---
def load_documents(input_paths: List[str]) -> List[Dict[str, Any]]:
    items = []
    for p in input_paths:
        ext = Path(p).suffix.lower()
        if ext == ".pdf":
            raw = extract_text_from_pdf(p)
        elif ext == ".docx":
            raw = extract_text_from_docx(p)
        elif ext == ".txt":
            raw = extract_text_from_txt(p)
        elif ext == ".csv":
            raw = extract_text_from_csv(p)
        elif ext == ".xlsx":
            raw = extract_text_from_xlsx(p)
        else:
            raw = ""
        items.append({"path": p, "ext": ext, "raw": raw})
    return items


def classify_items(items: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    for it in items:
        it["style"] = classify_document(it.get("raw", ""))
        it["template_name"] = choose_template(it["style"])
    return items


def summarize_items(items: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    for it in items:
        content = it.get("raw", "")
        style = it.get("style", "general")
        summary = LC_SUMMARIZER.invoke({"content": content, "style": style})
        bullets = generate_bulleted_points(Path(it["path"]).stem, n=5)
        it["summary"] = summary
        it["bullets"] = bullets
    return items


def build_payload(items: List[Dict[str, Any]], report_title: str) -> Dict[str, Any]:
    sections = []
    for it in items:
        sections.append({
            "file_name": Path(it["path"]).name,
            "style": it["style"],
            "template_name": it["template_name"],
            "summary": it.get("summary", ""),
            "bullets": it.get("bullets", []),
            "raw_excerpt": (it.get("raw", "")[:1500] + "...") if it.get("raw") else "",
        })
    return {"title": report_title, "sections": sections}


# --- Estado del grafo ---
class AgentState(TypedDict, total=False):
    input_paths: List[str]
    items: List[Dict[str, Any]]
    report_title: str
    payload: Dict[str, Any]


# --- Nodos ---
def node_load(state: AgentState) -> AgentState:
    paths = state.get("input_paths", [])
    return {"items": load_documents(paths)}

def node_classify(state: AgentState) -> AgentState:
    items = state.get("items", [])
    return {"items": classify_items(items)}

def node_summarize(state: AgentState) -> AgentState:
    items = state.get("items", [])
    return {"items": summarize_items(items)}

def node_payload(state: AgentState) -> AgentState:
    items = state.get("items", [])
    title = state.get("report_title", "Reporte consolidado")
    return {"payload": build_payload(items, title)}


# --- Construcción del grafo ---
def build_graph():
    sg = StateGraph(AgentState)

    sg.add_node("load", node_load)
    sg.add_node("classify", node_classify)
    sg.add_node("summarize", node_summarize)
    sg.add_node("build_payload", node_payload)   # 👈 nodo renombrado

    sg.set_entry_point("load")
    sg.add_edge("load", "classify")
    sg.add_edge("classify", "summarize")
    sg.add_edge("summarize", "build_payload")   # 👈 cambio aquí
    sg.add_edge("build_payload", END)           # 👈 cambio aquí

    return sg.compile()


# --- Ejecución completa ---
if __name__ == "__main__":
    input_paths = [
        "test/sample_docs/paper_example.pdf",
        "test/sample_docs/report_admin.docx",
        "test/sample_docs/notes.txt",
        "test/sample_docs/dataset.csv"
    ]

    app = build_graph()
    state = {"input_paths": input_paths, "report_title": "Reporte de prueba con Ollama"}
    result = app.invoke(state)

    # Exportar PDF final
    export_pdf(result["payload"], output_path="outputs/consolidated.pdf")