from sqlalchemy import Column, Integer, String, Float, DateTime, JSON, Text
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime

Base = declarative_base()


class Analysis(Base):
    __tablename__ = "analyses"
    
    id = Column(Integer, primary_key=True, index=True)
    image_filename = Column(String, index=True)
    upload_date = Column(DateTime, default=datetime.utcnow, index=True)
    
    # Quality Results
    quality_label = Column(String)          # GOOD, DEGRADED, POTENTIALLY_DEFECTIVE
    quality_score = Column(Float)           # 0-100
    
    # Confidence scores
    confidence_good = Column(Float)
    confidence_degraded = Column(Float)
    confidence_defective = Column(Float)
    
    # Features & Issues
    extracted_features = Column(JSON)       # All 11 features as JSON
    detected_issues = Column(JSON)          # List of issues
    
    # Metadata
    processing_time_ms = Column(Float)
