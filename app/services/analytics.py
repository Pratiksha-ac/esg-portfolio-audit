from sqlalchemy.orm import Session
from sqlalchemy import func

from app.models.esg import ESGRating


def sector_analysis(db: Session):

    data = (
        db.query(
            ESGRating.industry,
            func.avg(ESGRating.total_score).label("avg_score"),
            func.count(ESGRating.id).label("companies"),
        )
        .group_by(ESGRating.industry)
        .all()
    )

    return [
        {
            "industry": x.industry,
            "average_score": round(x.avg_score, 2),
            "companies": x.companies,
        }
        for x in data
    ]


def top_esg(db: Session):

    data = (
        db.query(ESGRating)
        .order_by(ESGRating.total_score.desc())
        .limit(10)
        .all()
    )

    return data


def worst_esg(db: Session):

    data = (
        db.query(ESGRating)
        .order_by(ESGRating.total_score.asc())
        .limit(10)
        .all()
    )

    return data