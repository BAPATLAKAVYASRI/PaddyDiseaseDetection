
"""LiSA-MobileNetV2 architecture for EnLiSA.

MobileNetV2 backbone with Swish activation and
Squeeze-and-Excitation attention.
"""

from __future__ import annotations

import tensorflow as tf


def squeeze_excite_block(
    inputs: tf.Tensor,
    ratio: int = 4,
    name: str = "se",
) -> tf.Tensor:
    """Apply channel-wise Squeeze-and-Excitation attention."""

    channels = int(inputs.shape[-1])

    se = tf.keras.layers.GlobalAveragePooling2D(
        keepdims=True,
        name=f"{name}_pool",
    )(inputs)

    se = tf.keras.layers.Conv2D(
        max(channels // ratio, 8),
        kernel_size=1,
        activation="swish",
        name=f"{name}_reduce",
    )(se)

    se = tf.keras.layers.Conv2D(
        channels,
        kernel_size=1,
        activation="sigmoid",
        name=f"{name}_expand",
    )(se)

    return tf.keras.layers.Multiply(name=f"{name}_scale")(
        [inputs, se]
    )


def build_lisa_mobilenetv2(
    input_shape: tuple[int, int, int] = (224, 224, 3),
    num_classes: int = 10,
    dropout_rate: float = 0.3,
    weights: str | None = "imagenet",
) -> tf.keras.Model:
    """Build the LiSA-MobileNetV2 image classification model."""

    inputs = tf.keras.Input(shape=input_shape, name="input_image")

    # MobileNetV2 backbone.
    backbone = tf.keras.applications.MobileNetV2(
        input_shape=input_shape,
        include_top=False,
        weights=weights,
        input_tensor=inputs,
    )

    # Fine-tuning will be configured in the training phase.
    backbone.trainable = False

    x = backbone.output

    # Channel attention.
    x = squeeze_excite_block(
        x,
        ratio=4,
        name="final_se_attention",
    )

    # Classification head.
    x = tf.keras.layers.GlobalAveragePooling2D(
        name="global_average_pooling"
    )(x)

    x = tf.keras.layers.BatchNormalization(
        name="head_batch_norm"
    )(x)

    x = tf.keras.layers.Dropout(
        dropout_rate,
        name="head_dropout",
    )(x)

    outputs = tf.keras.layers.Dense(
        num_classes,
        activation="softmax",
        name="disease_predictions",
    )(x)

    return tf.keras.Model(
        inputs=inputs,
        outputs=outputs,
        name="LiSA_MobileNetV2",
    )
