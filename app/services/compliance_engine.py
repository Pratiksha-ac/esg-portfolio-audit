def generate_compliance_report(df):

    total_holdings = len(df)

    report = {
        "status": "COMPLIANT",
        "risk_level": "LOW",
        "issues": [],
        "recommendations": []
    }


    # High risk exposure
    high_risk = len(
        df[df["risk"] == "High Risk"]
    )


    if total_holdings > 0:

        high_risk_percentage = (
            high_risk / total_holdings
        ) * 100

    else:

        high_risk_percentage = 0


    if high_risk_percentage > 20:

        report["status"] = "WARNING"
        report["risk_level"] = "HIGH"

        report["issues"].append(
            f"{high_risk_percentage:.2f}% holdings are high risk"
        )

        report["recommendations"].append(
            "Reduce exposure to high ESG risk companies"
        )


    # ESG score check

    avg_score = df["esg_score"].mean()


    if avg_score < 50:

        report["status"] = "WARNING"

        report["issues"].append(
            "Portfolio ESG score is below recommended level"
        )

        report["recommendations"].append(
            "Increase investment in ESG rated companies"
        )


    # Missing ESG data

    missing = df["esg_score"].isna().sum()


    if missing > 0:

        report["status"] = "WARNING"

        report["issues"].append(
            f"{missing} holdings missing ESG scores"
        )

        report["recommendations"].append(
            "Collect ESG ratings for missing companies"
        )


    report["metrics"] = {
        "total_holdings": total_holdings,
        "high_risk_holdings": high_risk,
        "high_risk_percentage": round(
            high_risk_percentage,2
        ),
        "average_esg_score": round(
            float(avg_score),2
        )
    }


    return report