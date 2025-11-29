# DOC_AGENT

Agente documental que procesa archivos (PDF, DOCX, TXT, CSV, XLSX), genera resúmenes y bullets con modelos locales vía Ollama, y exporta resultados en PDF/HTML.

---

## 🚀 Instalación

```bash
git clone https://github.com/<tu_usuario>/DOC_AGENT.git
cd DOC_AGENT
python -m venv .venv_deepseek

#activar entorno windows
.venv_deepseek\Scripts\activate

#linux/mac si tienen claro
source .venv_deepseek/bin/activate

🔹 Activar el agente Ollama
Instala Ollama desde https://ollama.com/download.

Verifica que Ollama está corriendo:

bash
ollama --version
Descarga el modelo que usarás (ejemplo gemma:2b):

bash
ollama pull gemma:2b
Prueba que responde:

bash
ollama run gemma:2b "Hola, dame un resumen en español"

Uso del agente
Valida los archivos de entrada:

bash
python run_smoke_test.py
Ejecuta el pipeline:

bash
python app.py
Revisa el PDF generado en outputs/consolidated.pdf.

📂 Flujo del pipeline
mermaid
flowchart TD
    A[Archivos de entrada] --> B[Extractores]
    B --> C[Clasificador de estilo]
    C --> D[LLM (Ollama)]
    D --> E[Resúmenes + Bullets]
    E --> F[Generador PDF]
    F --> G[outputs/consolidated.pdf]

    🎯 Objetivo
Este repositorio permite:

Procesar múltiples formatos de documentos.

Generar resúmenes automáticos en español.

Consolidar resultados en un PDF único.

Validar entradas antes de correr el pipeline.


---

👉 Con esto tu README queda completo: explica cómo activar el entorno virtual, cómo levantar Ollama y cómo correr el agente.  

4. El PDF se genera vacío
Síntoma: outputs/consolidated.pdf aparece pero sin contenido útil.

Solución:

Revisa que los documentos de prueba estén en test/sample_docs/.

Corre el validador:

bash
python run_smoke_test.py
Si Ollama no responde, el PDF se crea con placeholders. Asegúrate de que el modelo esté activo.



