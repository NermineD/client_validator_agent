import httpx
from config import settings


async def check_aml(name: str) -> dict:
    """
    Check name against AML/sanctions lists using OpenSanctions.
    Uses the /search/default endpoint to find entities matching the name.
    """
    score = 0
    details = {"name": name}

    if not settings.OPEN_SANCTIONS_API_KEY:
        details["warning"] = "OpenSanctions API key not configured"
        return {"score": 0, "details": details}

    url = "https://api.opensanctions.org/search/default"
    params = {
        "q": name,
        "schema": "Person",
        "limit": 5
    }
    headers = {
        "Authorization": f"ApiKey {settings.OPEN_SANCTIONS_API_KEY}"
    }

    try:
        async with httpx.AsyncClient(timeout=10) as client:
            response = await client.get(url, params=params, headers=headers)
            response.raise_for_status()
            data = response.json()
            
            # Check results for high-confidence matches
            results = data.get("results", [])
            matches = []
            
            for result in results:
                # OpenSanctions returns a score between 0 and 1
                match_score = result.get("score", 0)
                if match_score > 0.8:
                    matches.append({
                        "name": result.get("caption"),
                        "schema": result.get("schema"),
                        "countries": result.get("properties", {}).get("country", []),
                        "match_score": match_score
                    })
            
            if matches:
                score = 100
                details["matches"] = matches
                details["match_count"] = len(matches)
            else:
                details["status"] = "clean"
                
    except httpx.HTTPError as e:
        details["error"] = f"OpenSanctions API error: {str(e)}"
        # Don't fail the whole request, just return 0 score for this check
    except Exception as e:
        details["error"] = f"Unexpected error: {str(e)}"

    return {"score": score, "details": details}
