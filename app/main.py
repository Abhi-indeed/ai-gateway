from fastapi import FastAPI

app = FastAPI(
    title="Enterprise AI Gateway",
    description="Multi-tenant AI Gateway with rate limiting, failover, and observability.",
    version="0.1.0",
)


@app.get("/health", tags=["System"])
async def health_check():
    return {
        "status": "ok",
        "service": "ai-gateway",
        "version": "0.1.0",
    }