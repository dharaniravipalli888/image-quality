import cv2
import numpy as np
from config import FEATURES


def extract_features(image):
    """
    Extract 11 features from image (same as train_model.py)
    Returns: dict with feature names and values
    """
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    
    # Brightness
    brightness = float(np.mean(gray))
    
    # Contrast
    contrast = float(np.std(gray))
    
    # Sharpness (Laplacian variance)
    sharpness = float(cv2.Laplacian(gray, cv2.CV_64F).var())
    
    # Edge density
    edges = cv2.Canny(gray, 100, 200)
    edge_density = float(np.mean(edges > 0))
    
    # Pixel ratios
    dark_pixel_ratio = float(np.mean(gray < 50))
    bright_pixel_ratio = float(np.mean(gray > 200))
    very_dark_pixel_ratio = float(np.mean(gray < 25))
    very_bright_pixel_ratio = float(np.mean(gray > 230))
    
    # Intensity statistics
    median_intensity = float(np.median(gray))
    intensity_range = float(np.max(gray) - np.min(gray))
    
    # Mean gradient
    gradient_x = cv2.Sobel(gray, cv2.CV_64F, 1, 0, ksize=3)
    gradient_y = cv2.Sobel(gray, cv2.CV_64F, 0, 1, ksize=3)
    gradient_magnitude = np.sqrt(gradient_x ** 2 + gradient_y ** 2)
    mean_gradient = float(np.mean(gradient_magnitude))
    
    # Return features in exact order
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


def features_to_array(features_dict):
    """Convert features dict to numpy array in correct order"""
    values = [features_dict[name] for name in FEATURES]
    return np.array([values], dtype=np.float64)


def validate_image_file(filename):
    """Validate file extension"""
    allowed_extensions = {'.jpg', '.jpeg', '.png', '.bmp', '.gif', '.tiff'}
    file_ext = ''.join([c for c in filename if c != '.']).lower()
    
    for ext in allowed_extensions:
        if filename.lower().endswith(ext):
            return True
    
    raise ValueError(f"Invalid file type. Allowed: {allowed_extensions}")


def detect_issues(features_dict, confidence_dict):
    """
    Detect specific issues based on features
    Returns: list of detected issues
    """
    issues = []
    
    # Blur detection (low sharpness)
    if features_dict["sharpness"] < 50:
        issues.append({
            "type": "blur",
            "severity": "high" if features_dict["sharpness"] < 20 else "medium",
            "confidence": min(1.0, (50 - features_dict["sharpness"]) / 50)
        })
    
    # Underexposure detection (low brightness)
    if features_dict["brightness"] < 50:
        issues.append({
            "type": "underexposure",
            "severity": "high" if features_dict["brightness"] < 30 else "medium",
            "confidence": min(1.0, (50 - features_dict["brightness"]) / 50)
        })
    
    # Overexposure detection (high brightness)
    if features_dict["brightness"] > 200:
        issues.append({
            "type": "overexposure",
            "severity": "high" if features_dict["brightness"] > 230 else "medium",
            "confidence": min(1.0, (features_dict["brightness"] - 200) / 55)
        })
    
    # Low contrast detection
    if features_dict["contrast"] < 20:
        issues.append({
            "type": "low_contrast",
            "severity": "medium",
            "confidence": min(1.0, (20 - features_dict["contrast"]) / 20)
        })
    
    # Noise detection (high gradient with low sharpness)
    if features_dict["mean_gradient"] > 100 and features_dict["sharpness"] < 100:
        issues.append({
            "type": "noise",
            "severity": "low",
            "confidence": min(1.0, features_dict["mean_gradient"] / 200)
        })
    
    return issues
