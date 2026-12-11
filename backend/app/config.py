"""Application settings and path resolution for the EnLiSA backend."""

from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

BACKEND_ROOT = Path(__file__).resolve().parents[1]
REPO_ROOT = BACKEND_ROOT.parent


@dataclass(frozen=True)
class Settings:
    """Immutable backend configuration loaded from environment defaults."""

    app_name: str = os.getenv("APP_NAME", "EnLiSA Paddy Disease Detection API")
    app_env: str = os.getenv("APP_ENV", "development")
    max_upload_mb: int = int(os.getenv("MAX_UPLOAD_MB", "10"))
    cors_origins: tuple[str, ...] = tuple(
        origin.strip()
        for origin in os.getenv(
            "CORS_ORIGINS", "http://localhost:5173,http://127.0.0.1:5173"
        ).split(",")
        if origin.strip()
    )
    ml_config_path: Path = Path(
        os.getenv(
            "ML_CONFIG_PATH",
            str(REPO_ROOT / "ml-model" / "configs" / "project_config.json"),
        )
    ).resolve()
    ml_artifacts_dir: Path = Path(
        os.getenv("ML_ARTIFACTS_DIR", str(REPO_ROOT / "ml-model" / "artifacts"))
    ).resolve()
    ml_results_dir: Path = Path(
        os.getenv("ML_RESULTS_DIR", str(REPO_ROOT / "ml-model" / "results"))
    ).resolve()


settings = Settings()
