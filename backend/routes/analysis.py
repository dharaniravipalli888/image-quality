from fastapi import APIRouter, File, UploadFile, HTTPException, Depends
from datetime import datetime
import cv2
import numpy as np
from sqlalchemy.orm import Session

from helpers.model_loader import model_loader
from helpers.image_processor import (
    extract_features, 
    features_to_array, 
    validate_image_file,
    detect_issues
)
from database.db import get_db
from database.models import Analysis

router = APIRouter()


@router.post("/analyze")
async def analyze_image(file: UploadFile = File(...), db: Session = Depends(get_db)):
    """
    Upload and analyze an image for quality assessment.
    
    Returns:
    - quality_score (0-100)
    - quality_label (GOOD, DEGRADED, POTENTIALLY_DEFECTIVE)
    - confidence scores
    - detected issues
    - image features
    """
    try:
        # Start timer
        start_time = datetime.now()
        
        # Validate file
        try:
            validate_image_file(file.filename)
        except ValueError as e:
            raise HTTPException(status_code=400, detail=str(e))
        
        # Read image from upload
        contents = await file.read()
        nparr = np.frombuffer(contents, np.uint8)
        image = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
        
        if image is None:
            raise HTTPException(status_code=400, detail="Could not read image. Invalid format.")
        
        # Extract features
        features_dict = extract_features(image)
        features_array = features_to_array(features_dict)
        
        # Predict using model
        quality_label, confidence_dict = model_loader.predict(features_array)
        
        # Calculate quality score (0-100 based on max confidence)
        quality_score = max(confidence_dict.values()) * 100
        
        # Detect specific issues
        detected_issues = detect_issues(features_dict, confidence_dict)
        
        # Calculate processing time
        processing_time_ms = (datetime.now() - start_time).total_seconds() * 1000
        
        # Save to database
        db_analysis = Analysis(
            image_filename=file.filename,
            quality_label=quality_label,
            quality_score=quality_score,
            confidence_good=confidence_dict.get("GOOD", 0),
            confidence_degraded=confidence_dict.get("DEGRADED", 0),
            confidence_defective=confidence_dict.get("POTENTIALLY_DEFECTIVE", 0),
            extracted_features=features_dict,
            detected_issues=detected_issues,
            processing_time_ms=processing_time_ms
        )
        
        db.add(db_analysis)
        db.commit()
        db.refresh(db_analysis)
        
        return {
            "status": "success",
            "id": db_analysis.id,
            "analysis": {
                "quality_score": round(quality_score, 2),
                "quality_label": quality_label,
                "confidence": confidence_dict,
                "detected_issues": detected_issues,
                "image_statistics": features_dict,
                "processing_time_ms": round(processing_time_ms, 2)
            },
            "timestamp": db_analysis.upload_date
        }
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing image: {str(e)}")
