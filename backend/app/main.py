"""EnLiSA FastAPI application entry point (Phase 0 boilerplate).

Full model loading, inference, and Grad-CAM endpoints will be implemented in Phase 6.
"""

from __future__ import annotations

try:
    from fastapi import FastAPI
    from fastapi.middleware.cors import CORSMiddleware
except ImportError as exc:  # pragma: no cover - guards Phase 0 skeleton before pip install
    raise RuntimeError(
        "FastAPI is not installed in the active environment. "
        "Recreate backend/.venv with Python 3.11 and run `pip install -r requirements.txt`."
    ) from exc

from .config import settings

app = FastAPI(
    title=settings.app_name,
    version="0.1.0",
    description="Backend inference API for EnLiSA (LiSA-MobileNetV2 + EfficientNet-B0 ensemble).",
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
    """Basic liveness probe for Phase 0 verification."""
    return {
        "status": "ok",
        "environment": settings.app_env,
        "phase": "0-boilerplate",
    }
