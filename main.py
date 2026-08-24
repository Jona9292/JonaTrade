from fastapi import FastAPI, HTTPException
from datetime import datetime, timezone
import httpx

app = FastAPI(
    title="SMC Futures Scanner",
    description="Scanner Futures MEXC - données réelles",
    version="1.1.0"
)

MEXC_API = "https://api.mexc.com"


@app.get("/")
def home():
    return {
        "status": "online",
        "name": "SMC Futures Scanner",
        "version": "1.1.0",
        "message": "Backend opérationnel - MEXC connecté"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy",
        "timestamp": datetime.now(timezone.utc).isoformat()
    }


@app.get("/mexc/contracts")
async def get_contracts():

    url = f"{MEXC_API}/api/v1/contract/detail"

    try:
        async with httpx.AsyncClient(timeout=20) as client:
            response = await client.get(url)
            response.raise_for_status()
            data = response.json()

        contracts = data.get("data", [])

        usdt_contracts = [
            {
                "symbol": contract.get("symbol"),
                "display_name": contract.get("displayName"),
                "state": contract.get("state"),
                "price_scale": contract.get("priceScale")
            }
            for contract in contracts
            if contract.get("symbol", "").endswith("_USDT")
        ]

        return {
            "status": "success",
            "total_contracts": len(usdt_contracts),
            "contracts": usdt_contracts
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Erreur lors de la récupération des données MEXC : {str(e)}"
        )
