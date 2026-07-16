from fastapi import APIRouter
from sqlalchemy.orm import Session

from app.database.dependency import get_db
from app.services.esg_audit import audit_portfolio

from fastapi import Depends

router = APIRouter()


@router.get("/audit")
def run_audit(
    db: Session = Depends(get_db)
):
    return audit_portfolio(db)