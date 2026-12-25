
"""CPU-friendly training pipeline for LiSA-MobileNetV2."""

from pathlib import Path
import json
import tensorflow as tf

from configs.config_loader import load_project_config, resolve_repo_path
from dataset.preprocessing.tf_data_pipeline import build_dataset_from_csv
from lisa_mobilenetv2.model import build_lisa_mobilenetv2


def main():
    config = load_project_config()

    seed = config["project"]["random_seed"]
    tf.keras.utils.set_random_seed(seed)

    image_size = tuple(config["dataset"]["image_size"])
    num_classes = config["dataset"]["num_classes"]

    # Conservative settings for CPU and limited available RAM.
    batch_size = 4
    epochs = 1

    splits_dir = resolve_repo_path(config["paths"]["splits_dir"])
    data_dir = resolve_repo_path(config["paths"]["raw_data_dir"])
    artifacts_dir = resolve_repo_path(config["paths"]["artifacts_dir"])
    results_dir = resolve_repo_path(config["paths"]["results_dir"])

    artifacts_dir.mkdir(parents=True, exist_ok=True)
    results_dir.mkdir(parents=True, exist_ok=True)

    train_ds = build_dataset_from_csv(
        split_csv=splits_dir / "train.csv",
        data_dir=data_dir,
        image_size=image_size,
        batch_size=batch_size,
        preprocess_mode="mobilenet_v2",
        augment=True,
        shuffle=True,
        seed=seed,
        cache=False,
    )

    val_ds = build_dataset_from_csv(
        split_csv=splits_dir / "val.csv",
        data_dir=data_dir,
        image_size=image_size,
        batch_size=batch_size,
        preprocess_mode="mobilenet_v2",
        augment=False,
        shuffle=False,
        cache=False,
    )

    model = build_lisa_mobilenetv2(
        input_shape=(*image_size, 3),
        num_classes=num_classes,
        weights="imagenet",
    )

    model.compile(
        optimizer=tf.keras.optimizers.Adam(learning_rate=1e-3),
        loss="sparse_categorical_crossentropy",
        metrics=["accuracy"],
    )

    model.summary()

    model_path = artifacts_dir / "lisa_mobilenetv2_best.keras"

    callbacks = [
        tf.keras.callbacks.ModelCheckpoint(
            filepath=str(model_path),
            monitor="val_accuracy",
            save_best_only=True,
            mode="max",
            verbose=1,
        ),
        tf.keras.callbacks.CSVLogger(
            str(results_dir / "lisa_mobilenetv2_training_log.csv")
        ),
    ]

    history = model.fit(
    train_ds,
    validation_data=val_ds,
    epochs=epochs,
    steps_per_epoch=20,
    validation_steps=5,
    callbacks=callbacks,
    verbose=1,
    )

    history_data = {
        key: [float(value) for value in values]
        for key, values in history.history.items()
    }

    history_path = results_dir / "lisa_mobilenetv2_history.json"

    with history_path.open("w", encoding="utf-8") as file:
        json.dump(history_data, file, indent=4)

    print("\nInitial training completed.")
    print("Model saved to:", model_path)
    print("History saved to:", history_path)
    print("Training metrics:", history_data)


if __name__ == "__main__":
    main()
