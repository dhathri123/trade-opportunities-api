import httpx

async def fetch_market_data(sector: str):
    query = f"India {sector} market trade opportunities"
    url = "https://duckduckgo.com/?q=" + query + "&format=json"

    async with httpx.AsyncClient(timeout=10) as client:
        try:
            response = await client.get(url)
            return response.text[:4000]
        except Exception:
            return None
