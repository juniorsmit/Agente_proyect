import subprocess
import json
from typing import List
from langchain_core.runnables import RunnableLambda

SYSTEM_PROMPT = "Eres un asistente útil que redacta contenido claro, conciso y en español para documentos."

def ollama_chat(prompt: str, model: str = "gemma:2b") -> str:
    """
    Ejecuta Ollama con salida JSON. Si falla, hace fallback a texto plano.
    """
    try:
        # Primer intento con salida JSON
        result = subprocess.run(
            ["ollama", "run", model, "--json"],
            input=prompt.encode("utf-8"),
            capture_output=True,
            check=True
        )
        lines = result.stdout.decode("utf-8").splitlines()
        if not lines:
            return ""
        try:
            data = json.loads(lines[-1])
            return data.get("response", "").strip()
        except json.JSONDecodeError:
            return lines[-1].strip()
    except subprocess.CalledProcessError as e:
        print(f"⚠️ Ollama falló con JSON: {e}")
        # Fallback: salida en texto plano
        try:
            result = subprocess.run(
                ["ollama", "run", model],
                input=prompt.encode("utf-8"),
                capture_output=True,
                check=True
            )
            return result.stdout.decode("utf-8").strip()
        except subprocess.CalledProcessError as e2:
            print(f"⚠️ Ollama también falló en modo texto: {e2}")
            return "Resumen no disponible (error en Ollama)"

def generate_text(prompt: str) -> str:
    return ollama_chat(f"{SYSTEM_PROMPT}\n\nUsuario: {prompt}")

def summarize(content: str, style: str = "general") -> str:
    return ollama_chat(f"Resume el siguiente contenido con tono {style}, manteniendo claridad y estructura:\n\n{content}")

def generate_bulleted_points(topic: str, n: int = 5) -> List[str]:
    text = ollama_chat(f"Genera {n} puntos con viñetas breves y accionables sobre: {topic}. Devuélvelos como líneas separadas por salto de línea.")
    return [line.strip("-• ").strip() for line in text.splitlines() if line.strip()]

# ✅ LC_SUMMARIZER como RunnableLambda robusto
def _summary_lambda(inputs):
    if isinstance(inputs, dict):
        content = inputs.get("content", "")
        style = inputs.get("style", "general")
    else:
        content = str(inputs)
        style = "general"
    return summarize(content, style)

LC_SUMMARIZER = RunnableLambda(_summary_lambda)