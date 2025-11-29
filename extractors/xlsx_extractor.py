import pandas as pd

def extract_text_from_xlsx(file_path: str) -> str:
    sheets = pd.read_excel(file_path, sheet_name=None)
    text = []
    for name, df in sheets.items():
        text.append(f"--- Hoja: {name} ---\n{df.to_string(index=False)}")
    return "\n\n".join(text).strip()