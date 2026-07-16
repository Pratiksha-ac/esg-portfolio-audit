import pandas as pd

from sqlalchemy.orm import Session

from app.models.portfolio import PortfolioHolding


def load_portfolio_csv(
        file_path: str,
        db: Session
):

    df = pd.read_csv(file_path)

    for _, row in df.iterrows():

        holding = PortfolioHolding(
            ticker=row["ticker"],
            company=row["company"],
            sector=row["sector"],
            shares=row["shares"],
            market_value=row["market_value"]
        )

        db.add(holding)

    db.commit()

    return {
        "message": "Portfolio loaded successfully",
        "records": len(df)
    }