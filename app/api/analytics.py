
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.dependency import get_db
from app.services.analytics import (
    sector_analysis,
    top_esg,
    worst_esg,
)

router = APIRouter(
    prefix="/analytics",
    tags=["Analytics"],
)


@router.get("/sector")
def sector(db: Session = Depends(get_db)):
    return sector_analysis(db)


@router.get("/top")
def top(db: Session = Depends(get_db)):
    return top_esg(db)


@router.get("/worst")
def worst(db: Session = Depends(get_db)):
    return worst_esg(db)