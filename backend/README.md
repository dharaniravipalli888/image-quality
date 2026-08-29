# Backend API - FastAPI

## Setup Instructions

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Run the Server
```bash
cd backend
python main.py
```

Or with Uvicorn directly:
```bash
uvicorn main:app --reload
```

The server runs on `http://localhost:8000`

### 3. Access Documentation
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## API Endpoints

### Health Check
```
GET /api/health
```
Check if model is loaded and API is running.

### Analyze Image
```
POST /api/analyze
Content-Type: multipart/form-data

file: <image file>
```

Response:
```json
{
  "status": "success",
  "id": 1,
  "analysis": {
    "quality_score": 97.33,
    "quality_label": "GOOD",
    "confidence": {
      "GOOD": 0.9733,
      "DEGRADED": 0.0267,
      "POTENTIALLY_DEFECTIVE": 0.0
    },
    "detected_issues": [],
    "image_statistics": {
      "brightness": 77.66,
      "contrast": 58.42,
      "sharpness": 147.74,
      ...
    },
    "processing_time_ms": 245.5
  },
  "timestamp": "2026-08-29T10:30:00"
}
```

### Get History
```
GET /api/history?skip=0&limit=20
```

Response:
```json
{
  "status": "success",
  "total": 10,
  "skip": 0,
  "limit": 20,
  "items": [
    {
      "id": 1,
      "quality_label": "GOOD",
      "quality_score": 97.33,
      "timestamp": "2026-08-29T10:30:00",
      "image_filename": "test.jpg"
    }
  ]
}
```

### Get Specific Analysis
```
GET /api/analysis/{id}
```

## Database

SQLite database is automatically created in `backend/database/image_quality.db`

To reset the database:
```bash
rm database/image_quality.db
```

The tables will be recreated on next run.

## Project Structure

```
backend/
├── main.py                 # FastAPI app entry point
├── config.py              # Configuration
├── requirements.txt       # Dependencies
├── .env                   # Environment variables
│
├── database/
│   ├── db.py             # Database connection
│   ├── models.py         # SQLAlchemy models
│   └── image_quality.db  # SQLite database (auto-created)
│
├── helpers/
│   ├── model_loader.py   # Load & inference
│   └── image_processor.py # Feature extraction
│
└── routes/
    ├── health.py         # /api/health
    ├── analysis.py       # /api/analyze
    └── history.py        # /api/history, /api/analysis/{id}
```

## Testing the API

### Using cURL
```bash
# Health check
curl http://localhost:8000/api/health

# Analyze image
curl -X POST http://localhost:8000/api/analyze \
  -F "file=@/path/to/image.jpg"

# Get history
curl http://localhost:8000/api/history

# Get specific analysis
curl http://localhost:8000/api/analysis/1
```

### Using Python
```python
import requests

# Health check
response = requests.get('http://localhost:8000/api/health')
print(response.json())

# Analyze image
with open('image.jpg', 'rb') as f:
    files = {'file': f}
    response = requests.post('http://localhost:8000/api/analyze', files=files)
    print(response.json())

# Get history
response = requests.get('http://localhost:8000/api/history')
print(response.json())
```
