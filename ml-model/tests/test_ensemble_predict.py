
import numpy as np
import pytest

from ensemble.predict import enlisa_predict_with_review


def make_probabilities(rows=1, predicted_class=0, confidence=0.91):
    probabilities = np.full(
        (rows, 10),
        (1.0 - confidence) / 9
    )
    probabilities[:, predicted_class] = confidence
    return probabilities


def test_prediction_output_shape():
    mobile = make_probabilities(rows=3)
    efficient = make_probabilities(rows=3)

    result = enlisa_predict_with_review(mobile, efficient)

    assert len(result) == 3
    assert list(result.columns) == [
        "predicted_class",
        "predicted_disease",
        "confidence",
        "decision"
    ]


def test_fifty_fifty_ensemble():
    mobile = make_probabilities(predicted_class=2, confidence=0.90)
    efficient = make_probabilities(predicted_class=2, confidence=0.70)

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
    probabilities = make_probabilities()

    with pytest.raises(ValueError):
        enlisa_predict_with_review(
            probabilities, probabilities, threshold=1.5
        )


def test_nan_probabilities():
    probabilities = make_probabilities()
    probabilities[0, 0] = np.nan

    with pytest.raises(ValueError):
        enlisa_predict_with_review(probabilities, probabilities)


def test_infinite_probabilities():
    probabilities = make_probabilities()
    probabilities[0, 0] = np.inf

    with pytest.raises(ValueError):
        enlisa_predict_with_review(probabilities, probabilities)


def test_incorrect_class_count():
    mobile = np.full((1, 9), 1 / 9)
    efficient = np.full((1, 9), 1 / 9)

    with pytest.raises(ValueError):
        enlisa_predict_with_review(mobile, efficient)


def test_exact_threshold_boundary():
    mobile = make_probabilities(confidence=0.80)
    efficient = make_probabilities(confidence=0.80)

    result = enlisa_predict_with_review(
        mobile, efficient, threshold=0.80
    )

    assert result.iloc[0]["decision"] == "AUTO_ACCEPT"


def test_negative_probability():
    probabilities = make_probabilities()
    probabilities[0, 1] = -0.01

    with pytest.raises(ValueError):
        enlisa_predict_with_review(probabilities, probabilities)


def test_probability_above_one():
    probabilities = make_probabilities()
    probabilities[0, 0] = 1.01

    with pytest.raises(ValueError):
        enlisa_predict_with_review(probabilities, probabilities)


def test_probability_row_not_summing_to_one():
    probabilities = np.full((1, 10), 0.05)

    with pytest.raises(ValueError):
        enlisa_predict_with_review(probabilities, probabilities)
