import pandas as pd
from sqlalchemy import text

from app.database.database import engine


def load_esg_data():
    # Read CSV
    df = pd.read_csv("data/esg_ratings.csv")

    print(f"CSV Loaded: {len(df)} records")

    # Rename column to match database
    df = df.rename(columns={"name": "company"})

    # Keep only required columns
    df = df[
        [
            "ticker",
            "company",
            "industry",
            "environment_score",
            "social_score",
            "governance_score",
            "total_score",
            "total_grade",
            "total_level",
        ]
    ]

    # Clear existing data but keep table structure
    with engine.begin() as conn:
        conn.execute(text("TRUNCATE TABLE esg_ratings RESTART IDENTITY"))

    # Insert data
    df.to_sql(
        "esg_ratings",
        con=engine,
        if_exists="append",
        index=False,
        method="multi",
    )

    print("✅ Successfully imported ESG data!")


if __name__ == "__main__":
    load_esg_data()