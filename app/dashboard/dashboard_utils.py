import requests
import pandas as pd

BASE_URL = "http://127.0.0.1:8000"


def load_data():

    response = requests.get(f"{BASE_URL}/audit")
    response.raise_for_status()

    data = response.json()

    df = pd.DataFrame(data["holdings"])

    return data, df


def get_kpis(data):

    return {
        "portfolio_score": data["portfolio_esg_score"],
        "portfolio_value": data["total_market_value"],
        "holdings": data["number_of_holdings"],
    }


def compliance_summary(df):

    low = len(df[df["risk"] == "Low Risk"])
    medium = len(df[df["risk"] == "Medium Risk"])
    high = len(df[df["risk"] == "High Risk"])

    return {
        "low": low,
        "medium": medium,
        "high": high,
    }


def filter_data(df, risk=None):

    if risk and risk != "All":
        df = df[df["risk"] == risk]

    return df


def load_sector_data():

    response = requests.get(f"{BASE_URL}/analytics/sector")
    response.raise_for_status()

    return pd.DataFrame(response.json())


def load_top_data():

    response = requests.get(f"{BASE_URL}/analytics/top")
    response.raise_for_status()

    return pd.DataFrame(response.json())


def load_worst_data():

    response = requests.get(f"{BASE_URL}/analytics/worst")
    response.raise_for_status()

    return pd.DataFrame(response.json())