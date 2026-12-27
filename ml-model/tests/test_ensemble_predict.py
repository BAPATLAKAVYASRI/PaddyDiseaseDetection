
import numpy as np
import pytest

from ensemble.predict import enlisa_predict_with_review


def test_prediction_output_shape():
    mobile = np.full((3, 10), 0.01)
    efficient = np.full((3, 10), 0.01)

    mobile[:, 0] = 0.91
    efficient[:, 0] = 0.91

    result = enlisa_predict_with_review(mobile, efficient)

    assert len(result) == 3
    assert list(result.columns) == [
        "predicted_class",
        "predicted_disease",
        "confidence",
        "decision"
    ]


def test_fifty_fifty_ensemble():
    mobile = np.full((1, 10), 0.01)
    efficient = np.full((1, 10), 0.01)

    mobile[0, 2] = 0.90
    efficient[0, 2] = 0.70

    result = enlisa_predict_with_review(
        mobile, efficient, threshold=0.80
    )

    assert result.iloc[0]["predicted_class"] == 2
    assert np.isclose(result.iloc[0]["confidence"], 0.80)


def test_invalid_dimensions():
    mobile = np.ones((10,))
    efficient = np.ones((10,))

    with pytest.raises(ValueError):
        enlisa_predict_with_review(mobile, efficient)


def test_invalid_threshold():
    probabilities = np.full((1, 10), 0.1)

    with pytest.raises(ValueError):
        enlisa_predict_with_review(
            probabilities, probabilities, threshold=1.5
        )


def test_nan_probabilities():
    probabilities = np.full((1, 10), 0.1)
    probabilities[0, 0] = np.nan

    with pytest.raises(ValueError):
        enlisa_predict_with_review(
            probabilities, probabilities
        )


def test_infinite_probabilities():
    probabilities = np.full((1, 10), 0.1)
    probabilities[0, 0] = np.inf

    with pytest.raises(ValueError):
        enlisa_predict_with_review(
            probabilities, probabilities
        )


def test_incorrect_class_count():
    mobile = np.full((1, 9), 0.1)
    efficient = np.full((1, 9), 0.1)

    with pytest.raises(ValueError):
        enlisa_predict_with_review(mobile, efficient)


def test_exact_threshold_boundary():
    mobile = np.full((1, 10), 0.01)
    efficient = np.full((1, 10), 0.01)

    mobile[0, 0] = 0.80
    efficient[0, 0] = 0.80

    result = enlisa_predict_with_review(
        mobile, efficient, threshold=0.80
    )

    assert result.iloc[0]["decision"] == "AUTO_ACCEPT"
