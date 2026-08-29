import os
from pathlib import Path

# Paths
BASE_DIR = Path(__file__).parent
MODEL_PATH = BASE_DIR.parent / "model" / "image_quality_random_forest.pkl"
DB_PATH = BASE_DIR / "database" / "image_quality.db"

# Database
DATABASE_URL = f"sqlite:///{DB_PATH}"

# Model
MODEL_FILE = MODEL_PATH

# Class names
CLASS_NAMES = ["GOOD", "DEGRADED", "POTENTIALLY_DEFECTIVE"]

# Features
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
