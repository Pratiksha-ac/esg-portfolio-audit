from io import BytesIO

from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
)


def generate_pdf(report):

    buffer = BytesIO()

    doc = SimpleDocTemplate(buffer)

    styles = getSampleStyleSheet()

    elements = []

    elements.append(
        Paragraph(
            "<b>ESG Portfolio Audit Report</b>",
            styles["Title"],
        )
    )

    elements.append(Spacer(1, 20))

    elements.append(
        Paragraph(
            f"Portfolio ESG Score: {report['portfolio_esg_score']}",
            styles["Normal"],
        )
    )

    elements.append(
        Paragraph(
            f"Portfolio Value: ${report['total_market_value']:,.0f}",
            styles["Normal"],
        )
    )

    elements.append(
        Paragraph(
            f"Holdings: {report['number_of_holdings']}",
            styles["Normal"],
        )
    )

    elements.append(Spacer(1, 20))

    table_data = [
        [
            "Ticker",
            "Company",
            "ESG Score",
            "Grade",
            "Risk",
        ]
    ]

    for item in report["holdings"]:

        table_data.append(
            [
                item["ticker"],
                item["company"],
                item["esg_score"],
                item["grade"],
                item["risk"],
            ]
        )

    table = Table(table_data)

    table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), colors.darkgreen),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                ("GRID", (0, 0), (-1, -1), 1, colors.black),
                ("BACKGROUND", (0, 1), (-1, -1), colors.beige),
                ("ALIGN", (0, 0), (-1, -1), "CENTER"),
            ]
        )
    )

    elements.append(table)

    doc.build(elements)

    pdf = buffer.getvalue()

    buffer.close()

    return pdf