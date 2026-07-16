import plotly.express as px
import plotly.graph_objects as go


def gauge_chart(score):
    return go.Figure(
        go.Indicator(
            mode="gauge+number",
            value=score,
            title={"text": "ESG Score"},
            gauge={"axis": {"range": [0, 1000]}}
        )
    )


def risk_chart(df):
    return px.pie(
        df,
        names="risk",
        title="Risk Distribution"
    )


def company_chart(df):
    return px.bar(
        df,
        x="company",
        y="esg_score",
        color="risk",
        title="Company ESG Score"
    )


def grade_chart(df):
    return px.histogram(
        df,
        x="grade",
        title="Grade Distribution"
    )


def holdings_chart(df):
    return px.bar(
        df,
        x="company",
        y="market_value",
        title="Holdings"
    )


def sector_chart(df):
    return px.pie(
        df,
        names="company",
        values="market_value",
        title="Portfolio Distribution"
    )


def scatter_chart(df):
    return px.scatter(
        df,
        x="market_value",
        y="esg_score",
        color="risk",
        title="Risk vs ESG"
    )


def sector_bar(df):
    return px.bar(
        df,
        x=df.columns[0],
        y=df.columns[1],
        title="Sector Analysis"
    )


def sector_pie(df):
    return px.pie(
        df,
        names=df.columns[0],
        values=df.columns[1],
        title="Sector Split"
    )


def histogram(df):
    return px.histogram(
        df,
        x="esg_score",
        title="ESG Distribution"
    )


def box_plot(df):
    return px.box(
        df,
        y="esg_score",
        title="ESG Box Plot"
    )