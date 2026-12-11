"""Shared TensorFlow tf.data input pipelines for training, validation, and testing.

Supports multiple model-specific preprocessing modes so LiSA-MobileNetV2 and
EfficientNet-B0 can each receive the exact input scaling they expect while sharing
identical splits and batching logic.
"""

from __future__ import annotations

import csv
from pathlib import Path
from typing import Literal

import tensorflow as tf

from dataset.augmentation.augmentations import build_training_augmentation

PreprocessMode = Literal["rescale_0_1", "mobilenet_v2", "efficientnet"]


def load_split_records(split_csv: Path, data_dir: Path) -> tuple[list[str], list[int]]:
    """Read absolute image file paths and integer labels from a split CSV."""
    if not split_csv.is_file():
        raise FileNotFoundError(f"Split CSV not found: {split_csv}")

    image_paths: list[str] = []
    labels: list[int] = []
    with split_csv.open("r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            img_path = (data_dir / row["rel_path"]).resolve()
            image_paths.append(str(img_path))
            labels.append(int(row["class_idx"]))

    if not image_paths:
        raise ValueError(f"No records found in {split_csv}")

    return image_paths, labels


def _preprocess_tensor(image: tf.Tensor, mode: PreprocessMode) -> tf.Tensor:
    """Apply model-specific scaling to a float32 [0, 255] image tensor."""
    if mode == "rescale_0_1":
        return image / 255.0
    if mode == "mobilenet_v2":
        return tf.keras.applications.mobilenet_v2.preprocess_input(image)
    if mode == "efficientnet":
        # tf.keras.applications.EfficientNetB0 expects float32 in [0, 255]
        return image
    raise ValueError(f"Unsupported preprocess_mode: {mode}")


def build_dataset_from_csv(
    split_csv: Path,
    data_dir: Path,
    image_size: tuple[int, int] = (224, 224),
    batch_size: int = 32,
    preprocess_mode: PreprocessMode = "rescale_0_1",
    augment: bool = False,
    shuffle: bool = False,
    seed: int = 42,
    cache: bool = False,
) -> tf.data.Dataset:
    """Build a performant tf.data.Dataset from a split CSV file."""
    image_paths, labels = load_split_records(split_csv=split_csv, data_dir=data_dir)
    ds = tf.data.Dataset.from_tensor_slices((image_paths, labels))

    if shuffle:
        ds = ds.shuffle(buffer_size=len(image_paths), seed=seed, reshuffle_each_iteration=True)

    target_h, target_w = image_size

    def _decode_and_resize(path: tf.Tensor, label: tf.Tensor) -> tuple[tf.Tensor, tf.Tensor]:
        raw_bytes = tf.io.read_file(path)
        image = tf.image.decode_image(raw_bytes, channels=3, expand_animations=False)
        image.set_shape([None, None, 3])
        image = tf.image.resize(image, [target_h, target_w], method="bilinear")
        image = tf.cast(image, tf.float32)
        return image, label

    ds = ds.map(_decode_and_resize, num_parallel_calls=tf.data.AUTOTUNE)

    if cache:
        ds = ds.cache()

    ds = ds.batch(batch_size)

    if augment:
        aug_layer = build_training_augmentation(seed=seed)
        ds = ds.map(
            lambda imgs, lbls: (aug_layer(imgs, training=True), lbls),
            num_parallel_calls=tf.data.AUTOTUNE,
        )

    ds = ds.map(
        lambda imgs, lbls: (_preprocess_tensor(imgs, preprocess_mode), lbls),
        num_parallel_calls=tf.data.AUTOTUNE,
    )
    return ds.prefetch(tf.data.AUTOTUNE)
