from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet


def generate_report(score, matched, missing, suggestions, filename="resume_report.pdf"):
    styles = getSampleStyleSheet()

    doc = SimpleDocTemplate(filename)

    story = []

    story.append(Paragraph("<b>AI Resume Analysis Report</b>", styles["Title"]))

    story.append(Paragraph(f"<b>ATS Score:</b> {score}%", styles["BodyText"]))

    story.append(Paragraph("<b>Matched Skills</b>", styles["Heading2"]))
    for skill in matched:
        story.append(Paragraph(f"• {skill}", styles["BodyText"]))

    story.append(Paragraph("<b>Missing Skills</b>", styles["Heading2"]))
    for skill in missing:
        story.append(Paragraph(f"• {skill}", styles["BodyText"]))

    story.append(Paragraph("<b>AI Suggestions</b>", styles["Heading2"]))
    story.append(Paragraph(suggestions.replace("\n", "<br/>"), styles["BodyText"]))

    doc.build(story)

    return filename