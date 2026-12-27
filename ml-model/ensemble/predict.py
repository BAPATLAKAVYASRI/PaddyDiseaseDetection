
import numpy as np
import pandas as pd


CLASS_NAMES = [
    "bacterial_leaf_blight",
    "bacterial_leaf_streak",
    "bacterial_panicle_blight",
    "blast",
    "brown_spot",
    "dead_heart",
    "downy_mildew",
    "hispa",
    "normal",
    "tungro"
]


def enlisa_predict_with_review(
    mobile_probabilities,
    efficient_probabilities,
    threshold=0.80
):
    """
    Generate 50:50 ensemble predictions with confidence-based review.
    """

    if mobile_probabilities.shape != efficient_probabilities.shape:
        raise ValueError("Both prediction arrays must have the same shape.")

    if mobile_probabilities.ndim != 2:
        raise ValueError("Prediction arrays must be 2-dimensional.")

    if mobile_probabilities.shape[1] != len(CLASS_NAMES):
        raise ValueError("Expected probabilities for exactly 10 classes.")

    if not 0 <= threshold <= 1:
        raise ValueError("Threshold must be between 0 and 1.")

    if not (
        np.isfinite(mobile_probabilities).all()
        and np.isfinite(efficient_probabilities).all()
    ):
        raise ValueError("Prediction arrays contain invalid values.")

    ensemble = (
        0.5 * mobile_probabilities
        + 0.5 * efficient_probabilities
    )

    predicted_class = np.argmax(ensemble, axis=1)
    confidence = np.max(ensemble, axis=1)

    decisions = np.where(
        confidence >= threshold,
        "AUTO_ACCEPT",
        "HUMAN_REVIEW"
    )

    return pd.DataFrame({
        "predicted_class": predicted_class,
        "predicted_disease": [
            CLASS_NAMES[i] for i in predicted_class
        ],
        "confidence": confidence,
        "decision": decisions
    })
