---

# 🎯 Project Overview

The ESG Portfolio Audit Platform is an AI-powered financial analytics application that enables investors and analysts to evaluate investment portfolios based on Environmental, Social, and Governance (ESG) principles.

The platform combines traditional portfolio analytics with AI-generated insights to help users identify high-risk investments, assess ESG compliance, and make informed investment decisions.

It provides a modern web dashboard, REST APIs, AI-powered investment recommendations, and interactive analytics for portfolio management.

---

# ❓ Problem Statement

Many investors evaluate portfolios primarily on financial returns while overlooking ESG factors such as environmental sustainability, corporate governance, and social responsibility.

Without ESG analysis, investors may face:

- Increased investment risk
- Regulatory compliance challenges
- Poor sustainability ratings
- Limited visibility into ESG performance
- Lack of AI-assisted investment insights

This platform addresses these challenges by integrating ESG analytics with AI-driven recommendations.

---

# 💡 Solution

The ESG Portfolio Audit Platform provides:

- Automated ESG portfolio auditing
- ESG score calculation
- Company-wise ESG analysis
- Risk classification
- Interactive analytics dashboard
- AI-generated investment recommendations
- Portfolio compliance monitoring

---

# ✨ Key Features

## Portfolio Analysis

- Portfolio ESG Score
- Total Portfolio Value
- Number of Holdings
- ESG Grades
- Company ESG Scores

## Risk Analysis

- Low Risk
- Medium Risk
- High Risk

## Analytics Dashboard

- ESG Gauge Chart
- Risk Distribution
- ESG Score by Company
- Grade Distribution
- Portfolio Holdings
- Compliance Summary
- Sector Analysis
- Scatter Analysis

## AI Features

- ESG Investment Recommendations
- Sustainability Insights
- Portfolio Improvement Suggestions
- AI-generated Investment Advice using Google Gemini

## API Features

- RESTful FastAPI backend
- JSON responses
- Interactive Swagger Documentation
- Analytics APIs

---

# 🏗️ System Architecture

```
                   +--------------------+
                   |    Streamlit UI    |
                   +---------+----------+
                             |
                             |
                   HTTP Requests
                             |
                             v
                  +----------------------+
                  |      FastAPI API     |
                  +----------+-----------+
                             |
        +--------------------+--------------------+
        |                    |                    |
        |                    |                    |
        v                    v                    v
  PostgreSQL DB       ESG Analytics        Google Gemini
        |                                      AI
        |                    |
        +---------+----------+
                  |
                  v
        ESG Portfolio Dashboard
```

---

# 🔄 Application Workflow

1. User opens the Streamlit Dashboard.
2. Dashboard requests portfolio data from FastAPI.
3. FastAPI retrieves data from PostgreSQL.
4. ESG analytics are calculated.
5. Dashboard displays charts and metrics.
6. AI Advisor generates portfolio recommendations.
7. User downloads the ESG audit report.

---

# 📊 Dashboard Modules

## Portfolio KPIs

Displays:

- Portfolio ESG Score
- Portfolio Value
- Total Holdings

---

## ESG Charts

- ESG Gauge
- Risk Distribution
- Company ESG Scores
- Grade Distribution
- Holdings Overview

---

## Compliance Summary

Displays:

- Low Risk Holdings
- Medium Risk Holdings
- High Risk Holdings

---

## AI Investment Advisor

Provides:

- Investment Suggestions
- ESG Improvement Recommendations
- Sustainability Analysis

---

# 🌐 API Documentation

## GET /audit

Returns complete ESG portfolio information.

Example Response

```json
{
  "portfolio_esg_score": 84,
  "total_market_value": 1250000,
  "number_of_holdings": 10,
  "holdings": []
}
```

---

## GET /ai/advisor

Returns AI-generated investment advice.

---

## GET /analytics/sector

Returns sector-wise ESG information.

---

## GET /analytics/top

Returns top ESG companies.

---

## GET /analytics/worst

Returns lowest ESG companies.

---

# 📁 Folder Structure

```
esg-portfolio-audit/
│
├── app/
│   ├── api/
│   ├── dashboard/
│   │   ├── charts.py
│   │   ├── dashboard.py
│   │   ├── styles.py
│   │   └── utils.py
│   │
│   ├── database/
│   ├── models/
│   ├── schemas/
│   ├── services/
│   ├── seed/
│   └── main.py
│
├── docker-compose.yml
├── requirements.txt
├── README.md
└── .env
```

---

# 📸 Project Screenshots

## Dashboard

<img width="1902" height="910" alt="Screenshot 2026-07-16 081151" src="https://github.com/user-attachments/assets/504e8d93-73e6-4f4a-89bc-9eb3bde95c04" />


---

## Portfolio Analytics
<img width="1917" height="912" alt="Screenshot 2026-07-16 084600" src="https://github.com/user-attachments/assets/23ae7bbc-d104-4c97-b462-4991d0decfd2" />

<img width="1905" height="887" alt="Screenshot 2026-07-16 084610" src="https://github.com/user-attachments/assets/3e1d57b3-8f8f-4c82-9e8c-11fc65477568" />

<img width="1893" height="903" alt="Screenshot 2026-07-16 084636" src="https://github.com/user-attachments/assets/54a26598-769e-45e9-bb9b-002ba845c148" />

---

## AI ESG Advisor

<img width="1081" height="887" alt="Screenshot 2026-07-15 210119" src="https://github.com/user-attachments/assets/afb49da0-f234-433f-bf32-9896ecfa0aac" />


---

## Swagger API

<img width="1101" height="847" alt="Screenshot 2026-07-15 194224" src="https://github.com/user-attachments/assets/a57eb6d2-9ed5-454e-8048-e8f4a9a2b0d1" />


---

## PostgreSQL Database

> *(Add pgAdmin Screenshot Here)*

---

# 🔮 Future Enhancements

- Authentication & Authorization
- Portfolio History Tracking
- PDF Report Generation
- Email Notifications
- Live ESG Data Integration
- Cloud Deployment (AWS/Azure/GCP)
- Multi-user Support
- Portfolio Comparison
- Predictive ESG Analytics

---

# 👩‍💻 Author

**Pratiksha Chandanshiv**

Artificial Intelligence & Machine Learning Engineer

GitHub: https://github.com/Pratiksha-ac

LinkedIn: https://www.linkedin.com/in/pratiksha-chandanshiv/

---

# 🙏 Acknowledgements

- FastAPI
- Streamlit
- Plotly
- PostgreSQL
- SQLAlchemy
- Google Gemini
- Docker

---

# 📄 License

This project is licensed under the MIT License.
