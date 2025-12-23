from fastapi import FastAPI, Depends, HTTPException
from app.auth import verify_token
from app.rate_limiter import rate_limit
from app.services.search import fetch_market_data
from app.services.analysis import generate_analysis
from app.models import AnalysisResponse
from app.utils import validate_sector

app = FastAPI(
    title="Trade Opportunities API",
    description="AI-powered market trade analysis for Indian sectors",
    version="1.0.0"
)

@app.get("/analyze/{sector}", response_model=AnalysisResponse)
async def analyze_sector(
    sector: str,
    token: str = Depends(verify_token),
    _=Depends(rate_limit)
):
    sector = validate_sector(sector)

    market_data = await fetch_market_data(sector)
    if not market_data:
        raise HTTPException(status_code=502, detail="Market data unavailable")

    report = await generate_analysis(sector, market_data)

    return AnalysisResponse(
        sector=sector,
        report=report
    )
