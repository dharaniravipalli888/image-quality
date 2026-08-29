from pathlib import Path
import sys
import joblib
import cv2
import numpy as np


# ============================================================
# CONFIGURATION
# ============================================================

MODEL_DIR = Path(
    r"C:\Users\tarun\OneDrive\Documents\Desktop\IMAGE QUALITY\model"
)

MODEL_FILE = MODEL_DIR / "image_quality_random_forest.pkl"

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


# ============================================================
# LOAD MODEL
# ============================================================

def load_model():
    print("Loading trained model...")

    if not MODEL_FILE.exists():
        raise FileNotFoundError(
            f"\nModel not found:\n{MODEL_FILE}"
        )

    model = joblib.load(MODEL_FILE)

    print("Model loaded successfully.")

    print("\nModel classes:")
    for class_name in model.classes_:
        print(f"  - {class_name}")

    return model


# ============================================================
# LOAD IMAGE
# ============================================================

def load_image(image_path):
    image_path = Path(image_path)

    if not image_path.exists():
        raise FileNotFoundError(
            f"\nImage not found:\n{image_path}"
        )

    image = cv2.imread(str(image_path))

    if image is None:
        raise ValueError(
            f"\nCould not read image:\n{image_path}"
        )

    return image


# ============================================================
# EXTRACT FEATURES
# ============================================================

def extract_features(image):
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # --------------------------------------------------------
    # Brightness
    # --------------------------------------------------------

    brightness = float(np.mean(gray))

    # --------------------------------------------------------
    # Contrast
    # --------------------------------------------------------

    contrast = float(np.std(gray))

    # --------------------------------------------------------
    # Sharpness
    # Variance of Laplacian
    # --------------------------------------------------------

    sharpness = float(
        cv2.Laplacian(gray, cv2.CV_64F).var()
    )

    # --------------------------------------------------------
    # Edge density
    # --------------------------------------------------------

    edges = cv2.Canny(gray, 100, 200)

    edge_density = float(
        np.mean(edges > 0)
    )

    # --------------------------------------------------------
    # Pixel ratios
    # --------------------------------------------------------

    dark_pixel_ratio = float(
        np.mean(gray < 50)
    )

    bright_pixel_ratio = float(
        np.mean(gray > 200)
    )

    very_dark_pixel_ratio = float(
        np.mean(gray < 25)
    )

    very_bright_pixel_ratio = float(
        np.mean(gray > 230)
    )

    # --------------------------------------------------------
    # Intensity statistics
    # --------------------------------------------------------

    median_intensity = float(
        np.median(gray)
    )

    intensity_range = float(
        np.max(gray) - np.min(gray)
    )

    # --------------------------------------------------------
    # Mean gradient
    # --------------------------------------------------------

    gradient_x = cv2.Sobel(
        gray,
        cv2.CV_64F,
        1,
        0,
        ksize=3
    )

    gradient_y = cv2.Sobel(
        gray,
        cv2.CV_64F,
        0,
        1,
        ksize=3
    )

    gradient_magnitude = np.sqrt(
        gradient_x ** 2 +
        gradient_y ** 2
    )

    mean_gradient = float(
        np.mean(gradient_magnitude)
    )

    # --------------------------------------------------------
    # Return features in EXACT training order
    # --------------------------------------------------------

    features = {
        "brightness": brightness,
        "contrast": contrast,
        "sharpness": sharpness,
        "edge_density": edge_density,
        "dark_pixel_ratio": dark_pixel_ratio,
        "bright_pixel_ratio": bright_pixel_ratio,
        "very_dark_pixel_ratio": very_dark_pixel_ratio,
        "very_bright_pixel_ratio": very_bright_pixel_ratio,
        "median_intensity": median_intensity,
        "intensity_range": intensity_range,
        "mean_gradient": mean_gradient
    }

    return features


# ============================================================
# CREATE MODEL INPUT
# ============================================================

def create_model_input(features):
    values = [
        features[name]
        for name in FEATURES
    ]

    return np.array(
        [values],
        dtype=np.float64
    )


# ============================================================
# PREDICT
# ============================================================

def predict_image(model, X):
    prediction = model.predict(X)[0]

    probabilities = model.predict_proba(X)[0]

    # IMPORTANT:
    # Use model.classes_ so probabilities are matched
    # with the correct class.
    probability_dict = {
        class_name: float(probability)
        for class_name, probability
        in zip(model.classes_, probabilities)
    }

    return prediction, probability_dict


# ============================================================
# PRINT FEATURES
# ============================================================

def print_features(features):
    print("\n" + "=" * 70)
    print("OPENCV FEATURES")
    print("=" * 70)

    for feature_name in FEATURES:
        value = features[feature_name]

        print(
            f"{feature_name:28s}: {value:.6f}"
        )


# ============================================================
# PRINT PREDICTION
# ============================================================

def print_prediction(
    image_path,
    image,
    prediction,
    probability_dict
):

    height, width = image.shape[:2]

    print("\n" + "=" * 70)
    print("IMAGE QUALITY PREDICTION")
    print("=" * 70)

    print("\nImage:")
    print(image_path)

    print(
        f"\nImage size: {width} x {height} pixels"
    )

    print("\n" + "-" * 70)
    print("PREDICTION")
    print("-" * 70)

    print(
        f"\nQuality: {prediction}"
    )

    print("\nConfidence:")

    # --------------------------------------------------------
    # IMPORTANT:
    # Sort only for display.
    # The probabilities themselves are already correctly
    # matched using model.classes_.
    # --------------------------------------------------------

    sorted_probabilities = sorted(
        probability_dict.items(),
        key=lambda item: item[1],
        reverse=True
    )

    for class_name, probability in sorted_probabilities:

        print(
            f"  {class_name:25s}: "
            f"{probability * 100:6.2f}%"
        )


# ============================================================
# MAIN
# ============================================================

def main():

    # --------------------------------------------------------
    # Check command-line argument
    # --------------------------------------------------------

    if len(sys.argv) != 2:

        print(
            "\nUsage:"
        )

        print(
            '  python test.py "C:\\path\\to\\image.jpg"'
        )

        print(
            "\nExample:"
        )

        print(
            '  python test.py "C:\\Users\\pavan\\Downloads\\testimage.jpg"'
        )

        sys.exit(1)

    image_path = Path(sys.argv[1])

    print("\n" + "=" * 70)
    print("IMAGE QUALITY TEST")
    print("=" * 70)

    # --------------------------------------------------------
    # Load model
    # --------------------------------------------------------

    model = load_model()

    # --------------------------------------------------------
    # Load image
    # --------------------------------------------------------

    print(
        f"\nAnalyzing image: {image_path}"
    )

    image = load_image(image_path)

    # --------------------------------------------------------
    # Extract features
    # --------------------------------------------------------

    features = extract_features(image)

    # --------------------------------------------------------
    # Create model input
    # --------------------------------------------------------

    X = create_model_input(features)

    # --------------------------------------------------------
    # Verify feature count
    # --------------------------------------------------------

    if X.shape[1] != len(FEATURES):

        raise ValueError(
            "\nFeature count mismatch."
            f"\nExpected: {len(FEATURES)}"
            f"\nGot: {X.shape[1]}"
        )

    # --------------------------------------------------------
    # Prediction
    # --------------------------------------------------------

    prediction, probability_dict = predict_image(
        model,
        X
    )

    # --------------------------------------------------------
    # Display results
    # --------------------------------------------------------

    print_prediction(
        image_path,
        image,
        prediction,
        probability_dict
    )

    print_features(features)

    print("\n" + "=" * 70)
    print("PREDICTION COMPLETE")
    print("=" * 70)


# ============================================================
# ENTRY POINT
# ============================================================

if __name__ == "__main__":
    main()