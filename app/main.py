from fastapi import FastAPI
from app.api.audit import router as audit_router
from app.api.esg import router as esg_router
from app.api.ai import router as ai_router
from app.api.report import router as report_router
from app.api.compliance import router as compliance_router

from app.api.portfolio import router as portfolio_router

from app.database.database import Base, engine

from app.models.portfolio import PortfolioHolding
from app.models.esg import ESGRating
from app.api.analytics import router as analytics_router


Base.metadata.create_all(bind=engine)


app = FastAPI(
    title="ESG Portfolio Auditing & Investment Compliance Pipeline",
    version="1.0.0"
)


app.include_router(portfolio_router)
app.include_router(esg_router)
app.include_router(audit_router)
app.include_router(report_router)
app.include_router(analytics_router)
app.include_router(compliance_router)
app.include_router(ai_router)


@app.get("/")
async def root():
    return {
        "message": "Welcome to ESG Portfolio Auditing API"
    }


@app.get("/health")
async def health():
    return {
        "status": "healthy"
    }