from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet


def generate_report(profile, stocks, bonds, cash, risk):

    doc = SimpleDocTemplate("financial_report.pdf")

    styles = getSampleStyleSheet()

    elements = []

    title = Paragraph(
        "AI Financial Advisor Report",
        styles['Title']
    )

    elements.append(title)

    elements.append(Spacer(1, 12))

    profile_text = Paragraph(
        f"<b>Investor Profile:</b> {profile}",
        styles['BodyText']
    )

    elements.append(profile_text)

    allocation_text = Paragraph(
        f"<b>Portfolio Allocation:</b><br/>"
        f"Stocks: {stocks}%<br/>"
        f"Bonds: {bonds}%<br/>"
        f"Cash: {cash}%",
        styles['BodyText']
    )

    elements.append(allocation_text)

    risk_text = Paragraph(
        f"<b>Risk Analysis:</b> {risk}",
        styles['BodyText']
    )

    elements.append(risk_text)

    doc.build(elements)