import os
import sys
import requests
from dotenv import load_dotenv
from fastmcp import FastMCP

load_dotenv()

API_KEY = os.getenv("GST_API_KEY")
BASE_URL = "https://sheet.gstincheck.co.in/check"

mcp = FastMCP("GST MCP Server")


def _fetch_gstin(gstin: str) -> dict:
    if not API_KEY:
        raise ValueError("GST_API_KEY is not set in environment")
    url = f"{BASE_URL}/{API_KEY}/{gstin}"
    try:
        response = requests.get(url, timeout=15)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.Timeout:
        raise RuntimeError(f"Request timed out for GSTIN: {gstin}")
    except requests.exceptions.RequestException as e:
        raise RuntimeError(f"API request failed: {str(e)}")


@mcp.tool()
def verify_gstin(gstin: str) -> dict:
    """Verify if a GSTIN is valid and active."""
    try:
        data = _fetch_gstin(gstin)
        return {
            "gstin": gstin,
            "valid": data.get("flag", False),
            "status": data.get("data", {}).get("sts", "Unknown") if data.get("flag") else "Invalid",
            "message": data.get("message", ""),
        }
    except Exception as e:
        return {"gstin": gstin, "valid": False, "error": str(e)}


@mcp.tool()
def get_business_details(gstin: str) -> dict:
    """Get full business details for a GSTIN."""
    try:
        data = _fetch_gstin(gstin)
        if not data.get("flag"):
            return {"gstin": gstin, "valid": False, "message": data.get("message", "Invalid GSTIN")}
        business = data.get("data", {})
        return {
            "gstin": gstin,
            "valid": True,
            "legal_name": business.get("lgnm"),
            "trade_name": business.get("tradeNam"),
            "status": business.get("sts"),
            "registration_date": business.get("rgdt"),
            "business_type": business.get("dty"),
            "state": business.get("pradr", {}).get("adr"),
            "nature_of_business": business.get("nba"),
            "taxpayer_type": business.get("ctb"),
        }
    except Exception as e:
        return {"gstin": gstin, "valid": False, "error": str(e)}


@mcp.tool()
def bulk_verify_gstins(gstins: list[str]) -> list[dict]:
    """Verify multiple GSTINs and return their validity status."""
    results = []
    for gstin in gstins:
        try:
            data = _fetch_gstin(gstin)
            results.append({
                "gstin": gstin,
                "valid": data.get("flag", False),
                "status": data.get("data", {}).get("sts", "Unknown") if data.get("flag") else "Invalid",
                "legal_name": data.get("data", {}).get("lgnm") if data.get("flag") else None,
                "message": data.get("message", ""),
            })
        except Exception as e:
            results.append({"gstin": gstin, "valid": False, "error": str(e)})
    return results


if __name__ == "__main__":
    mcp.run(transport="stdio")




    const apiKey = "sk-test-1234567890abcdef"
