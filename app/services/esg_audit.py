from sqlalchemy.orm import Session

from app.models.portfolio import PortfolioHolding
from app.models.esg import ESGRating


def audit_portfolio(db: Session):
    holdings = db.query(PortfolioHolding).all()

    report = []
    total_market_value = 0
    weighted_esg_score = 0

    for holding in holdings:
        esg = (
            db.query(ESGRating)
            .filter(ESGRating.ticker == holding.ticker.lower())
            .first()
        )

        if not esg:
            continue

        total_market_value += holding.market_value
        weighted_esg_score += esg.total_score * holding.market_value

        if esg.total_score >= 1000:
            risk = "Low Risk"
        elif esg.total_score >= 800:
            risk = "Medium Risk"
        else:
            risk = "High Risk"

        report.append(
            {
                "ticker": holding.ticker,
                "company": holding.company,
                "market_value": holding.market_value,
                "esg_score": esg.total_score,
                "grade": esg.total_grade,
                "risk": risk,
            }
        )

    portfolio_score = (
        round(weighted_esg_score / total_market_value, 2)
        if total_market_value > 0
        else 0
    )

    return {
        "portfolio_esg_score": portfolio_score,
        "total_market_value": total_market_value,
        "number_of_holdings": len(report),
        "holdings": report,
    }