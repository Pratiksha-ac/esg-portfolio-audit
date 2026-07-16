import streamlit as st
import requests

from styles import load_css
from charts import sector_bar

from dashboard_utils import (
    load_data,
    get_kpis,
    filter_data,
    compliance_summary,
    load_sector_data,
    load_top_data,
    load_worst_data,
    load_compliance,
    load_ai_advice,
)
from charts import (
    gauge_chart,
    risk_chart,
    company_chart,
    grade_chart,
    holdings_chart,
    sector_chart,
    scatter_chart,
    sector_bar,
    sector_pie,
    histogram,
    box_plot,
)

#####################################################
# Page Config
#####################################################

st.set_page_config(
    page_title="ESG Portfolio Dashboard",
    page_icon="🌱",
    layout="wide"
)

st.markdown(load_css(), unsafe_allow_html=True)

st.title("🌱 ESG Portfolio Auditing Dashboard")

#####################################################
# Load Data
#####################################################


try:

    data, df = load_data()
    sector_df = load_sector_data()
    top_df = load_top_data()
    worst_df = load_worst_data()

except Exception as e:

    st.error(f"Unable to connect to FastAPI:\n\n{e}")
    st.stop()


#####################################################
# Sidebar
#####################################################

st.sidebar.header("Filters")

risk = st.sidebar.selectbox(
    "Risk Level",
    ["All", "Low Risk", "Medium Risk", "High Risk"]
)

search = st.sidebar.text_input("Search Company")

df = filter_data(df, risk)

if search:

    df = df[
        df["company"].str.contains(search, case=False)
    ]

#####################################################
# KPI Cards
#####################################################

kpi = get_kpis(data)

c1, c2, c3 = st.columns(3)

c1.metric(
    "Portfolio ESG Score",
    kpi["portfolio_score"]
)

c2.metric(
    "Portfolio Value",
    f"${kpi['portfolio_value']:,.0f}"
)

c3.metric(
    "Holdings",
    kpi["holdings"]
)

#####################################################
# Charts Row 1
#####################################################

left, right = st.columns(2)

with left:

    st.plotly_chart(
        gauge_chart(kpi["portfolio_score"]),
        width="stretch"
    )

with right:

    st.plotly_chart(
        risk_chart(df),
        width="stretch"
    )

#####################################################
# Charts Row 2
#####################################################

left, right = st.columns(2)

with left:

    st.subheader("ESG Score by Company")

    st.plotly_chart(
        company_chart(df),
        width="stretch"
    )

with right:

    st.subheader("Grade Distribution")

    st.plotly_chart(
        grade_chart(df),
        width="stretch"
    )

#####################################################
# Charts Row 3
#####################################################

left, right = st.columns(2)

with left:

    st.subheader("Sector Distribution")

    st.plotly_chart(
        sector_chart(df),
        width="stretch"
    )

with right:

    st.subheader("Risk vs ESG Score")

    st.plotly_chart(
        scatter_chart(df),
        width="stretch"
    )

#####################################################
# Top Holdings
#####################################################

st.subheader("Top Holdings")

st.plotly_chart(
    holdings_chart(df),
    width="stretch"
)

#####################################################
# Compliance Summary
#####################################################

summary = compliance_summary(df)

st.subheader("Compliance Summary")

c1, c2, c3 = st.columns(3)

c1.success(f"✅ Low Risk : {summary['low']}")

c2.warning(f"⚠ Medium Risk : {summary['medium']}")

c3.error(f"❌ High Risk : {summary['high']}")

#####################################################
# Holdings Table
#####################################################

st.subheader("Portfolio Holdings")

st.dataframe(
    df,
    width="stretch"
)

#####################################################
# Download CSV
#####################################################

csv = df.to_csv(index=False)

st.download_button(
    label="📥 Download Audit Report",
    data=csv,
    file_name="audit_report.csv",
    mime="text/csv"
)

#####################################################
# AI ESG Advisor
#####################################################

st.divider()

st.header("🤖 AI ESG Investment Advisor")

try:

    response = requests.get(
        "http://127.0.0.1:8000/ai/advisor",
        timeout=30
    )

    if response.status_code == 200:

        advice = response.json()["advice"]

        st.success(advice)

    else:

        st.error("Unable to generate AI advice.")

except Exception as e:

    st.error(f"AI Service Error:\n\n{e}")
    #####################################################
# Advanced Analytics
#####################################################

st.divider()

st.header("📊 Advanced Analytics")

left, right = st.columns(2)

with left:

    st.plotly_chart(
        sector_bar(sector_df),
        width="stretch"
    )

with right:

    st.plotly_chart(
        sector_pie(sector_df),
        width="stretch"
    )

st.plotly_chart(
    histogram(df),
    width="stretch"
)

st.plotly_chart(
    box_plot(df),
    width="stretch"
)

st.subheader("🏆 Top 10 ESG Companies")

st.dataframe(
    top_df,
    width="stretch"
)

st.subheader("⚠ Bottom 10 ESG Companies")

st.dataframe(
    worst_df,
    width="stretch"
)
#####################################################
# Compliance Intelligence
#####################################################


st.divider()

st.header("📋 ESG Compliance Intelligence")


try:

    compliance = load_compliance()


    c1, c2 = st.columns(2)


    c1.metric(
        "Compliance Status",
        compliance["status"]
    )


    c2.metric(
        "Risk Level",
        compliance["risk_level"]
    )


    st.subheader("Issues")

    if compliance["issues"]:

        for issue in compliance["issues"]:
            st.warning(issue)

    else:

        st.success(
            "No compliance issues detected"
        )


    st.subheader("Recommendations")

    for rec in compliance["recommendations"]:
        st.info(rec)


except Exception as e:

    st.error(e)



#####################################################
# AI Advisor
#####################################################


st.divider()

st.header("🤖 Gemini ESG Investment Advisor")


try:

    ai = load_ai_advice()


    st.success(
        ai["advice"]
    )


except Exception as e:

    st.error(e)