from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from pathlib import Path

def export_pdf(payload: dict, output_path: str = "outputs/consolidated.pdf"):
    doc = SimpleDocTemplate(output_path, pagesize=A4)
    styles = getSampleStyleSheet()
    story = []

    story.append(Paragraph(payload.get("title", "Reporte"), styles["Title"]))
    story.append(Spacer(1, 20))

    for section in payload.get("sections", []):
        story.append(Paragraph(f"<b>Archivo:</b> {section['file_name']}", styles["Heading2"]))
        story.append(Paragraph(f"<b>Estilo:</b> {section['style']}", styles["Normal"]))
        story.append(Spacer(1, 10))
        story.append(Paragraph(f"<b>Resumen:</b>", styles["Heading3"]))
        story.append(Paragraph(section["summary"], styles["Normal"]))
        story.append(Spacer(1, 10))
        story.append(Paragraph(f"<b>Puntos clave:</b>", styles["Heading3"]))
        for bullet in section["bullets"]:
            story.append(Paragraph(f"• {bullet}", styles["Normal"]))
        story.append(Spacer(1, 10))
        story.append(Paragraph(f"<b>Fragmento original:</b>", styles["Heading3"]))
        story.append(Paragraph(section["raw_excerpt"], styles["Normal"]))
        story.append(Spacer(1, 20))

    doc.build(story)
    print(f"✅ PDF generado con ReportLab en: {output_path}")