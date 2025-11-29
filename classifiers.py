def classify_document(text: str) -> str:
    """
    Regla simple:
    - Si contiene palabras clave científicas, clasifica como 'scientific'.
    - Si no, 'general'.
    """
    t = (text or "").lower()
    scientific_keys = ["abstract", "method", "results", "discussion", "references",
                       "introduction", "materials", "experiments", "hypothesis"]
    score = sum(1 for k in scientific_keys if k in t)
    return "scientific" if score >= 2 else "general"

def choose_template(style: str) -> str:
    return "scientific.html.j2" if style == "scientific" else "general.html.j2"