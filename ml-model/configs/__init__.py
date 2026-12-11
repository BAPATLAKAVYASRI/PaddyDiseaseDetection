"""Configuration module for EnLiSA."""

from .config_loader import DEFAULT_CONFIG_PATH, REPO_ROOT, load_project_config, resolve_repo_path

__all__ = [
    "DEFAULT_CONFIG_PATH",
    "REPO_ROOT",
    "load_project_config",
    "resolve_repo_path",
]
