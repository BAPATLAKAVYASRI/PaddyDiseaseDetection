
import json
from pathlib import Path

import numpy as np
import tensorflow as tf
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    precision_recall_fscore_support,
)

from configs.config_loader import load_project_config, resolve_repo_path
from dataset.preprocessing.tf_data_pipeline import build_dataset_from_csv


def main():
    config = load_project_config()

    image_size = tuple(config["dataset"]["image_size"])
    num_classes = config["dataset"]["num_classes"]
    seed = config["project"]["random_seed"]

    tf.keras.utils.set_random_seed(seed)

    splits_dir = resolve_repo_path(config["paths"]["splits_dir"])
    data_dir = resolve_repo_path(config["paths"]["raw_data_dir"])
    artifacts_dir = resolve_repo_path(config["paths"]["artifacts_dir"])
    metrics_dir = resolve_repo_path(config["paths"]["results_dir"]) / "metrics"

    metrics_dir.mkdir(parents=True, exist_ok=True)

    model_path = artifacts_dir / "lisa_mobilenetv2_best.keras"

    print("Loading trained model...")
    model = tf.keras.models.load_model(model_path)

    print("Preparing complete validation dataset...")

    val_ds = build_dataset_from_csv(
        split_csv=splits_dir / "val.csv",
        data_dir=data_dir,
        image_size=image_size,
        batch_size=4,
        preprocess_mode="mobilenet_v2",
        augment=False,
        shuffle=False,
        seed=seed,
        cache=False,
    )

    print("Evaluating all validation images...")

    y_true = np.concatenate([
        labels.numpy() for _, labels in val_ds
    ])

    predictions = model.predict(val_ds, verbose=1)
    y_pred = np.argmax(predictions, axis=1)

    accuracy = accuracy_score(y_true, y_pred)

    precision, recall, f1, _ = precision_recall_fscore_support(
        y_true,
        y_pred,
        average="macro",
        zero_division=0,
    )

    class_names = config["dataset"]["class_names"]

    report = classification_report(
        y_true,
        y_pred,
        target_names=class_names,
        output_dict=True,
        zero_division=0,
    )

    matrix = confusion_matrix(y_true, y_pred).tolist()

    results = {
        "model": "LiSA_MobileNetV2",
        "validation_images": int(len(y_true)),
        "accuracy": float(accuracy),
        "macro_precision": float(precision),
        "macro_recall": float(recall),
        "macro_f1_score": float(f1),
        "classification_report": report,
        "confusion_matrix": matrix,
    }

    output_path = metrics_dir / "lisa_mobilenetv2_evaluation.json"

    with output_path.open("w", encoding="utf-8") as file:
        json.dump(results, file, indent=4)

    print("\n========== EVALUATION RESULTS ==========")
    print("Validation images:", len(y_true))
    print(f"Accuracy:         {accuracy:.4f}")
    print(f"Macro Precision:  {precision:.4f}")
    print(f"Macro Recall:     {recall:.4f}")
    print(f"Macro F1 Score:   {f1:.4f}")

    print("\nClassification Report:")
    print(classification_report(
        y_true,
        y_pred,
        target_names=class_names,
        zero_division=0,
    ))

    print("\nConfusion Matrix:")
    print(np.array(matrix))

    print("\nResults saved to:", output_path)


if __name__ == "__main__":
    main()
