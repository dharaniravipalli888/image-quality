from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from sqlalchemy import desc

from database.db import get_db
from database.models import Analysis

router = APIRouter()


@router.get("/history")
async def get_history(skip: int = Query(0, ge=0), limit: int = Query(20, ge=1, le=100), db: Session = Depends(get_db)):
    """Get analysis history with pagination"""
    try:
        # Get total count
        total = db.query(Analysis).count()
        
        # Get paginated results
        analyses = db.query(Analysis).order_by(desc(Analysis.upload_date)).offset(skip).limit(limit).all()
        
        items = [
            {
                "id": a.id,
                "quality_label": a.quality_label,
                "quality_score": a.quality_score,
                "timestamp": a.upload_date,
                "image_filename": a.image_filename
            }
            for a in analyses
        ]
        
        return {
            "status": "success",
            "total": total,
            "skip": skip,
            "limit": limit,
            "items": items
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/analysis/{analysis_id}")
async def get_analysis(analysis_id: int, db: Session = Depends(get_db)):
    """Get specific analysis details"""
    try:
        analysis = db.query(Analysis).filter(Analysis.id == analysis_id).first()
        
        if not analysis:
            raise HTTPException(status_code=404, detail="Analysis not found")
        
        return {
            "status": "success",
            "analysis": {
                "id": analysis.id,
                "image_filename": analysis.image_filename,
                "quality_score": analysis.quality_score,
                "quality_label": analysis.quality_label,
                "confidence": {
                    "GOOD": analysis.confidence_good,
                    "DEGRADED": analysis.confidence_degraded,
                    "POTENTIALLY_DEFECTIVE": analysis.confidence_defective
                },
                "detected_issues": analysis.detected_issues,
                "image_statistics": analysis.extracted_features,
                "processing_time_ms": analysis.processing_time_ms,
                "timestamp": analysis.upload_date
            }
        }
    
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
