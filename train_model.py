from pathlib import Path
import json
import joblib
import pandas as pd

from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    precision_recall_fscore_support
)


# ============================================================
# CONFIGURATION
# ============================================================

DATASET_DIR = Path(r"C:\Users\pavan\Desktop\task\quality_dataset")
MODEL_DIR = DATASET_DIR / "trained_model"

TRAIN_FILE = DATASET_DIR / "train.csv"
VALIDATION_FILE = DATASET_DIR / "validation.csv"
TEST_FILE = DATASET_DIR / "test.csv"

FEATURES = [
    "brightness",
    "contrast",
    "sharpness",
    "edge_density",
    "dark_pixel_ratio",
    "bright_pixel_ratio",
    "very_dark_pixel_ratio",
    "very_bright_pixel_ratio",
    "median_intensity",
    "intensity_range",
    "mean_gradient"
]

TARGET = "quality_label"
CLASS_NAMES = ["GOOD", "DEGRADED", "POTENTIALLY_DEFECTIVE"]

MODEL_DIR.mkdir(parents=True, exist_ok=True)


# ============================================================
# LOAD + PREPARE DATA
# ============================================================

def load_data():
    train = pd.read_csv(TRAIN_FILE)
    validation = pd.read_csv(VALIDATION_FILE)
    test = pd.read_csv(TEST_FILE)
    print(f"Train: {len(train):,} | Validation: {len(validation):,} | Test: {len(test):,}")
    return train, validation, test


def prepare_data(train, validation, test):
    for feature in FEATURES:
        if feature not in train.columns:
            raise ValueError(f"Missing feature: {feature}")

    X_train, y_train = train[FEATURES].copy(), train[TARGET].copy()
    X_validation, y_validation = validation[FEATURES].copy(), validation[TARGET].copy()
    X_test, y_test = test[FEATURES].copy(), test[TARGET].copy()

    for name, X in [("train", X_train), ("validation", X_validation), ("test", X_test)]:
        if X.isna().sum().sum() > 0:
            raise ValueError(f"Missing values found in {name} features.")

    for name, y in [("train", y_train), ("validation", y_validation), ("test", y_test)]:
        unknown = set(y.unique()) - set(CLASS_NAMES)
        if unknown:
            raise ValueError(f"Unknown labels in {name}: {unknown}")

    return X_train, y_train, X_validation, y_validation, X_test, y_test


# ============================================================
# TRAIN / EVALUATE
# ============================================================

def train_random_forest(X_train, y_train, n_estimators=300, max_depth=None,
                         min_samples_leaf=1, max_features="sqrt"):
    model = RandomForestClassifier(
        n_estimators=n_estimators,
        max_depth=max_depth,
        min_samples_leaf=min_samples_leaf,
        max_features=max_features,
        class_weight="balanced",
        random_state=42,
        n_jobs=-1
    )
    model.fit(X_train, y_train)
    return model


def evaluate_model(model, X, y, dataset_name):
    predictions = model.predict(X)
    accuracy = accuracy_score(y, predictions)
    precision, recall, f1, _ = precision_recall_fscore_support(
        y, predictions, labels=CLASS_NAMES, zero_division=0
    )

    print(f"\n{dataset_name} RESULTS  |  Accuracy: {accuracy:.4f}")
    for i, class_name in enumerate(CLASS_NAMES):
        print(f"  {class_name:25s} P={precision[i]:.4f}  R={recall[i]:.4f}  F1={f1[i]:.4f}")

    return {
        "accuracy": float(accuracy),
        "precision": {CLASS_NAMES[i]: float(precision[i]) for i in range(len(CLASS_NAMES))},
        "recall": {CLASS_NAMES[i]: float(recall[i]) for i in range(len(CLASS_NAMES))},
        "f1": {CLASS_NAMES[i]: float(f1[i]) for i in range(len(CLASS_NAMES))}
    }


# ============================================================
# HYPERPARAMETER SEARCH
# ============================================================

def tune_model(X_train, y_train, X_validation, y_validation):
    print("\nTUNING MODEL...")

    configurations = [
        {"n_estimators": 200, "max_depth": None, "min_samples_leaf": 1, "max_features": "sqrt"},
        {"n_estimators": 300, "max_depth": None, "min_samples_leaf": 1, "max_features": "sqrt"},
        {"n_estimators": 400, "max_depth": None, "min_samples_leaf": 1, "max_features": "sqrt"},
        {"n_estimators": 300, "max_depth": 20, "min_samples_leaf": 1, "max_features": "sqrt"},
        {"n_estimators": 300, "max_depth": 30, "min_samples_leaf": 1, "max_features": "sqrt"},
        {"n_estimators": 300, "max_depth": None, "min_samples_leaf": 2, "max_features": "sqrt"},
        {"n_estimators": 300, "max_depth": None, "min_samples_leaf": 1, "max_features": 0.8},
    ]

    best_model, best_accuracy, best_config = None, -1, None

    for i, config in enumerate(configurations, start=1):
        model = train_random_forest(X_train, y_train, **config)
        accuracy = accuracy_score(y_validation, model.predict(X_validation))
        print(f"  [{i}/{len(configurations)}] {config} -> val_acc={accuracy:.4f}")

        if accuracy > best_accuracy:
            best_accuracy, best_model, best_config = accuracy, model, config

    print(f"\nBest config: {best_config} (val_acc={best_accuracy:.4f})")
    return best_model, best_config


# ============================================================
# CONFUSION MATRIX (CSV only)
# ============================================================

def save_confusion_matrix(model, X_test, y_test):
    predictions = model.predict(X_test)
    cm = confusion_matrix(y_test, predictions, labels=CLASS_NAMES)
    cm_df = pd.DataFrame(cm, index=CLASS_NAMES, columns=CLASS_NAMES)

    csv_file = MODEL_DIR / "test_confusion_matrix.csv"
    cm_df.to_csv(csv_file)

    print("\nTEST CONFUSION MATRIX")
    print(cm_df)
    print(f"Saved: {csv_file}")


# ============================================================
# CLASSIFICATION REPORT (console only)
# ============================================================

def print_classification_report(model, X_test, y_test):
    predictions = model.predict(X_test)
    report = classification_report(
        y_test, predictions, labels=CLASS_NAMES,
        target_names=CLASS_NAMES, digits=4, zero_division=0
    )
    print("\nFINAL TEST CLASSIFICATION REPORT")
    print(report)


# ============================================================
# SAVE MODEL
# ============================================================

def save_model(model, config, test_results):
    model_file = MODEL_DIR / "image_quality_random_forest.pkl"
    joblib.dump(model, model_file)
    print(f"\nModel saved: {model_file}")

    model_info = {
        "model_type": "RandomForestClassifier",
        "features": FEATURES,
        "target": TARGET,
        "classes": CLASS_NAMES,
        "best_configuration": config,
        "test_results": test_results
    }

    info_file = MODEL_DIR / "model_info.json"
    with open(info_file, "w", encoding="utf-8") as f:
        json.dump(model_info, f, indent=4)
    print(f"Model info saved: {info_file}")


# ============================================================
# MAIN
# ============================================================

def main():
    train, validation, test = load_data()
    X_train, y_train, X_val, y_val, X_test, y_test = prepare_data(train, validation, test)

    best_model, best_config = tune_model(X_train, y_train, X_val, y_val)

    evaluate_model(best_model, X_val, y_val, "VALIDATION")
    test_results = evaluate_model(best_model, X_test, y_test, "TEST")

    save_confusion_matrix(best_model, X_test, y_test)
    print_classification_report(best_model, X_test, y_test)
    save_model(best_model, best_config, test_results)

    print(f"\nDone. Model directory: {MODEL_DIR}")


if __name__ == "__main__":
    main()