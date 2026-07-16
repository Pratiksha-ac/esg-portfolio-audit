from fastapi import APIRouter

from app.services.esg_loader import load_esg_data

router = APIRouter(
    prefix="/esg",
    tags=["ESG"]
)


@router.post("/load")
def load_esg():
    load_esg_data()

    return {
        "message": "ESG data loaded successfully."
    }