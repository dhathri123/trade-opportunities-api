import os
import httpx

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

async def generate_analysis(sector: str, data: str):
    prompt = f"""
Analyze the Indian {sector} sector using the following market data.
Produce a structured markdown report with:
- Market Overview
- Current Trade Opportunities
- Key Drivers
- Risks
- Short-term Outlook
"""

    payload = {
        "contents": [{
            "parts": [{
                "text": prompt + "\n\n" + data
            }]
        }]
    }

    async with httpx.AsyncClient() as client:
        response = await client.post(
            f"https://generativelanguage.googleapis.com/v1beta/models/gemini-pro:generateContent?key={GEMINI_API_KEY}",
            json=payload
        )
        result = response.json()
        return result["candidates"][0]["content"]["parts"][0]["text"]
