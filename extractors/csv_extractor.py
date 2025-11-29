import pandas as pd

def extract_text_from_csv(file_path: str) -> str:
    try:
        df = pd.read_csv(file_path)
        return df.to_string()
    except pd.errors.EmptyDataError:
        print(f"⚠️ El archivo CSV '{file_path}' está vacío.")
        return ""
    except Exception as e:
        print(f"⚠️ Error leyendo CSV '{file_path}': {e}")
        return ""