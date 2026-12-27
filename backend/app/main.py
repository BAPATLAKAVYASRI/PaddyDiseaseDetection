"""EnLiSA FastAPI application."""
from __future__ import annotations

from fastapi import FastAPI, File, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware

from .config import settings
from .services.inference import InvalidImageError, predict_image

app = FastAPI(
    title=settings.app_name,
    version="1.0.0",
    description="EnLiSA paddy leaf disease detection API.",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=list(settings.cors_origins),
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/api/health", tags=["Health"])
def health_check() -> dict[str, str]:
    return {
        "status": "ok",
        "environment": settings.app_env,
        "phase": "inference-ready",
    }


@app.post("/api/predict", tags=["Prediction"])
async def predict(file: UploadFile = File(...)):
    """Accept a leaf image and return an EnLiSA prediction."""
    max_bytes = settings.max_upload_mb * 1024 * 1024
    contents = await file.read(max_bytes + 1)

    if not contents:
        raise HTTPException(status_code=400, detail="Uploaded file is empty.")

    if len(contents) > max_bytes:
        raise HTTPException(
            status_code=413,
            detail=f"Image must be smaller than {settings.max_upload_mb} MB.",
        )

    try:
        return predict_image(contents)
    except InvalidImageError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    except FileNotFoundError as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc
    except Exception as exc:
        raise HTTPException(
            status_code=500,
            detail="Prediction failed. Check the backend logs.",
        ) from exc
