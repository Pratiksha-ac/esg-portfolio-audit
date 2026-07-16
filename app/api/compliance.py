from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

import pandas as pd

from app.database.dependency import get_db
from app.models.portfolio import PortfolioHolding

from app.services.compliance_engine import generate_compliance_report


router = APIRouter(
    prefix="/compliance",
    tags=["Compliance"]
)


@router.get("/report")
def compliance_report(
    db: Session = Depends(get_db)
):

    holdings = db.query(
        PortfolioHolding
    ).all()


    data = []

    for h in holdings:

        data.append(
            {
                "company": h.company,
                "sector": h.sector,
                "risk": h.risk,
                "esg_score": h.esg_score,
                "market_value": h.market_value
            }
        )


    df = pd.DataFrame(data)


    report = generate_compliance_report(df)


    return report