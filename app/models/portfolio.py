from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import Float

from app.database.database import Base


class PortfolioHolding(Base):

    __tablename__ = "portfolio_holdings"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    ticker = Column(
        String,
        nullable=False
    )

    company = Column(
        String,
        nullable=False
    )

    sector = Column(
        String,
        nullable=False
    )

    shares = Column(
        Integer,
        nullable=False
    )

    market_value = Column(
        Float,
        nullable=False
    )