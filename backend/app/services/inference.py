"""EnLiSA model loading and image inference service."""
from __future__ import annotations

import sys
import threading
from io import BytesIO
from pathlib import Path

import numpy as np
import tensorflow as tf
from PIL import Image, UnidentifiedImageError

from ..config import settings

REPO_ROOT = Path(__file__).resolve().parents[2]
ML_ROOT = REPO_ROOT / "ml-model"

if str(ML_ROOT) not in sys.path:
    sys.path.insert(0, str(ML_ROOT))

from ensemble.predict import enlisa_predict_with_review

MOBILE_FILE = "lisa_mobilenetv2_stage2_best.keras"
EFFICIENT_FILE = "efficientnet_b0_stage2_continued_best.keras"

_models = None
_model_lock = threading.Lock()


class InvalidImageError(ValueError):
    """Raised when the uploaded file is not a valid image."""


def _load_models():
    global _models

    if _models is not None:
        return _models

    with _model_lock:
        if _models is None:
            mobile_path = settings.ml_artifacts_dir / MOBILE_FILE
            efficient_path = settings.ml_artifacts_dir / EFFICIENT_FILE

            for path in (mobile_path, efficient_path):
                if not path.is_file():
                    raise FileNotFoundError(f"Model checkpoint not found: {path}")

            mobile = tf.keras.models.load_model(mobile_path, compile=False)
            efficient = tf.keras.models.load_model(efficient_path, compile=False)
            _models = (mobile, efficient)

    return _models


def predict_image(image_bytes: bytes) -> dict:
    """Run both models and return the EnLiSA ensemble prediction."""
    try:
        with Image.open(BytesIO(image_bytes)) as source:
            image = source.convert("RGB")
            image = image.resize((224, 224), Image.Resampling.BILINEAR)
            pixels = np.asarray(image, dtype=np.float32)
    except (UnidentifiedImageError, OSError, Image.DecompressionBombError) as exc:
        raise InvalidImageError("The uploaded file is not a valid supported image.") from exc

    mobile_input = tf.keras.applications.mobilenet_v2.preprocess_input(
        pixels.copy()
    )[None, ...]

    # EfficientNet-B0 expects float32 pixels in the 0-255 range.
    efficient_input = pixels[None, ...]

    mobile_model, efficient_model = _load_models()

    mobile_probabilities = mobile_model(mobile_input, training=False).numpy()
    efficient_probabilities = efficient_model(efficient_input, training=False).numpy()

    result = enlisa_predict_with_review(
        mobile_probabilities,
        efficient_probabilities,
        threshold=0.80,
    ).iloc[0]

    return {
        "disease": str(result["predicted_disease"]),
        "confidence": float(result["confidence"]),
        "decision": str(result["decision"]),
        "isDemo": False,
    }
