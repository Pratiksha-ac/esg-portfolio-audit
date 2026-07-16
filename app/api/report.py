from fastapi import APIRouter
from fastapi.responses import Response
from sqlalchemy.orm import Session
from fastapi import Depends

from app.database.dependency import get_db
from app.services.esg_audit import audit_portfolio
from app.services.pdf_report import generate_pdf

router = APIRouter(
    prefix="/report",
    tags=["Report"],
)


@router.get("/pdf")
def download_pdf(
    db: Session = Depends(get_db),
):

    report = audit_portfolio(db)

    pdf = generate_pdf(report)

    return Response(
        content=pdf,
        media_type="application/pdf",
        headers={
            "Content-Disposition": "attachment; filename=esg_audit_report.pdf"
        },
    )