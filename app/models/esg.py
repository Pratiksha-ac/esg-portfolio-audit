from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import Float

from app.database.database import Base


class ESGRating(Base):

    __tablename__ = "esg_ratings"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    ticker = Column(
        String,
        nullable=False,
        unique=True
    )

    company = Column(
        String,
        nullable=False
    )

    industry = Column(
        String,
        nullable=True
    )

    environment_score = Column(
        Float,
        nullable=True
    )

    social_score = Column(
        Float,
        nullable=True
    )

    governance_score = Column(
        Float,
        nullable=True
    )

    total_score = Column(
        Float,
        nullable=True
    )

    total_grade = Column(
        String,
        nullable=True
    )

    total_level = Column(
        String,
        nullable=True
    )