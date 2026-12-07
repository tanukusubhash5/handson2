from fastapi import FastAPI
from fastapi.responses import JSONResponse

from app.routes.devices import router
from app.services.device_service import DeviceAlreadyExistsError, DeviceNotFoundError


app = FastAPI(
    title="NetPulse Network Monitoring",
    description="A modular in-memory device monitoring API.",
)
app.include_router(router)


@app.exception_handler(DeviceAlreadyExistsError)
async def already_exists_handler(request, exc: DeviceAlreadyExistsError):
    return JSONResponse(
        status_code=409,
        content={"detail": f"Device {exc.args[0]} already exists"},
    )


@app.exception_handler(DeviceNotFoundError)
async def not_found_handler(request, exc: DeviceNotFoundError):
    return JSONResponse(
        status_code=404,
        content={"detail": f"Device {exc.args[0]} not found"},
    )


@app.get("/")
def root() -> dict[str, str]:
    return {
        "message": "NetPulse Network Monitoring API",
        "docs": "/docs",
        "health": "/health",
    }
