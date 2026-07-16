from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.dependency import get_db
from app.services.portfolio_loader import load_portfolio_csv


router = APIRouter(
    prefix="/portfolio",
    tags=["Portfolio"]
)


@router.post("/load")
def load_portfolio(
    db: Session = Depends(get_db)
):

    return load_portfolio_csv(
        "data/portfolio.csv",
        db
    )