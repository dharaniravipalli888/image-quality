import joblib
import logging
from pathlib import Path
from config import MODEL_FILE, CLASS_NAMES

logger = logging.getLogger(__name__)


class ModelLoader:
    """Singleton model loader"""
    _instance = None
    model = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance
    
    def load_model(self):
        """Load model from pickle file"""
        if self.model is None:
            if not Path(MODEL_FILE).exists():
                raise FileNotFoundError(f"Model not found: {MODEL_FILE}")
            
            self.model = joblib.load(MODEL_FILE)
            logger.info(f"Model loaded from {MODEL_FILE}")
        
        return self.model
    
    def predict(self, features_array):
        """
        Make prediction
        Returns: (prediction, confidence_dict)
        """
        model = self.load_model()
        
        prediction = model.predict(features_array)[0]
        probabilities = model.predict_proba(features_array)[0]
        
        # Create confidence dictionary
        confidence_dict = {
            class_name: float(prob)
            for class_name, prob in zip(model.classes_, probabilities)
        }
        
        return prediction, confidence_dict
    
    def get_classes(self):
        """Get model classes"""
        model = self.load_model()
        return list(model.classes_)


# Singleton instance
model_loader = ModelLoader()
