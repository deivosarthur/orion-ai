from pathlib import Path

from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import Paragraph, SimpleDocTemplate

entrada = Path("data/documentos/fuente/01_reglamento.md")
salida = Path("data/documentos/Reglamento_Prueba.pdf")

styles = getSampleStyleSheet()

doc = SimpleDocTemplate(str(salida))

contenido = []

for linea in entrada.read_text(encoding="utf-8").splitlines():
    if linea.strip():
        contenido.append(
            Paragraph(linea, styles["BodyText"])
        )

doc.build(contenido)

print("✅ PDF generado correctamente.")