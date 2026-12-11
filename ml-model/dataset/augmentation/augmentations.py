"""Training-only image augmentation layers for EnLiSA."""

from __future__ import annotations

import tensorflow as tf


def build_training_augmentation(seed: int = 42) -> tf.keras.Sequential:
    """Create deterministic Keras augmentation pipeline applied only to training images.

    Expects float32 images in [0, 255] range before model-specific rescaling.
    """
    return tf.keras.Sequential(
        [
            tf.keras.layers.RandomFlip("horizontal_and_vertical", seed=seed),
            tf.keras.layers.RandomRotation(0.12, fill_mode="reflect", seed=seed),
            tf.keras.layers.RandomZoom(0.10, fill_mode="reflect", seed=seed),
            tf.keras.layers.RandomContrast(0.10, seed=seed),
        ],
        name="paddy_train_augmentation",
    )
