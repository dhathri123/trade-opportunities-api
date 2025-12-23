from pydantic import BaseModel

class AnalysisResponse(BaseModel):
    sector: str
    report: str
