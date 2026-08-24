from fastapi import FastAPI, HTTPException
import httpx

app = FastAPI(title="SMC Futures Scanner")

MEXC = "https://api.mexc.com"


@app.get("/")
def home():
    return {
        "status": "online",
        "scanner": "SMC Futures Scanner"
    }


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.get("/mexc/contracts")
async def contracts():
    try:
        async with httpx.AsyncClient(timeout=20) as client:
            r = await client.get(
                f"{MEXC}/api/v1/contract/detail"
            )

        r.raise_for_status()
        data = r.json()

        contracts = []

        for c in data.get("data", []):
            symbol = c.get("symbol", "")

            if symbol.endswith("_USDT"):
                contracts.append({
                    "symbol": symbol,
                    "state": c.get("state"),
                    "priceScale": c.get("priceScale"),
                    "volScale": c.get("volScale")
                })

        return {
            "status": "success",
            "count": len(contracts),
            "contracts": contracts
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
    )
