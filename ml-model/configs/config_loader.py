"""Configuration loading utilities for EnLiSA ML pipelines."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_CONFIG_PATH = Path(__file__).resolve().parent / "project_config.json"


def load_project_config(config_path: Path | None = None) -> dict[str, Any]:
    """Load the central project configuration JSON file."""
    target = config_path or DEFAULT_CONFIG_PATH
    with target.open("r", encoding="utf-8") as f:
        return json.load(f)


def resolve_repo_path(relative_path: str) -> Path:
    """Resolve a repository-relative path into an absolute Path object."""
    return (REPO_ROOT / relative_path).resolve()
