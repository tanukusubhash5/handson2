from fastapi import FastAPI

from app.routes.devices import router


app = FastAPI(
    title="NetPulse Network Monitoring",
    description="A modular in-memory device monitoring API.",
)
app.include_router(router)


@app.get("/")
def root() -> dict[str, str]:
    return {
        "message": "NetPulse Network Monitoring API",
        "docs": "/docs",
        "health": "/health",
    }
