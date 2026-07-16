from fastapi import APIRouter, Depends

from sqlalchemy.orm import Session
import pandas as pd

from app.database.dependency import get_db
from app.models.portfolio import PortfolioHolding

from app.services.compliance_engine import generate_compliance_report
from app.services.ai_advisor import generate_portfolio_advice


router = APIRouter(
    prefix="/ai",
    tags=["AI Advisor"]
)


@router.get("/advisor")
def ai_advisor(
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
                "risk": h.risk,
                "esg_score": h.esg_score,
                "market_value": h.market_value
            }
        )


    df = pd.DataFrame(data)


    compliance = generate_compliance_report(df)


    advice = generate_portfolio_advice(
        compliance
    )


    return {
        "compliance": compliance,
        "advice": advice
    }