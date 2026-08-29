from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from routes import health, analysis, history

# Initialize FastAPI app
app = FastAPI(
    title="Image Quality & Defect Detection API",
    description="AI-powered image quality assessment",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routes
app.include_router(health.router, prefix="/api", tags=["health"])
app.include_router(analysis.router, prefix="/api", tags=["analysis"])
app.include_router(history.router, prefix="/api", tags=["history"])


@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "Image Quality Detection API",
        "version": "1.0.0",
        "docs": "/docs",
        "health": "/api/health"
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
