# Image Quality & Defect Detection System

An AI-powered full-stack application for automated image quality assessment and defect detection using machine learning.

## 🎯 Features

- **Automated Image Analysis**: AI-powered image quality assessment and defect detection
- **Quality Scoring**: Generates quality scores and labels (GOOD, FAIR, POOR)
- **Defect Detection**: Identifies and classifies image defects
- **Analysis History**: Stores and retrieves previous analysis results
- **RESTful API**: FastAPI backend with full Swagger/OpenAPI documentation
- **Interactive UI**: React-based frontend for easy image uploads and result visualization
- **Database Persistence**: SQLite database for storing analysis history

## 🛠 Technology Stack

### Backend
- **FastAPI**: Modern Python web framework for building APIs
- **Python 3.8+**: Programming language
- **SQLite**: Lightweight database
- **scikit-learn**: Machine learning library for model inference
- **OpenCV**: Computer vision library for image processing
- **NumPy & Pandas**: Data processing and numerical computing

### Frontend
- **React**: JavaScript library for building user interfaces
- **Node.js & npm**: JavaScript runtime and package manager
- **CSS**: Styling

### ML/Model
- **scikit-learn**: Model training and prediction
- **joblib**: Model persistence and loading

## 📁 Project Structure

```
IMAGE QUALITY/
├── README.md                        # This file
├── QUICK_START.md                   # Quick start guide
├── requirements.txt                 # Root-level Python dependencies
├── test_model.py                    # Model testing script
├── train_model.py                   # Model training script
│
├── backend/                         # FastAPI backend
│   ├── main.py                      # Application entry point
│   ├── config.py                    # Configuration settings
│   ├── requirements.txt             # Backend dependencies
│   ├── README.md                    # Backend documentation
│   │
│   ├── database/
│   │   ├── __init__.py
│   │   ├── db.py                    # Database initialization
│   │   ├── models.py                # Database schema (SQLAlchemy models)
│   │   └── image_quality.db         # SQLite database (auto-created)
│   │
│   ├── helpers/
│   │   ├── __init__.py
│   │   ├── model_loader.py          # Load trained model and perform predictions
│   │   └── image_processor.py       # Image feature extraction and preprocessing
│   │
│   └── routes/
│       ├── __init__.py
│       ├── health.py                # GET /api/health
│       ├── analysis.py              # POST /api/analyze
│       └── history.py               # GET /api/history
│
├── frontend/                        # React frontend
│   ├── package.json                 # Node dependencies
│   ├── README.md                    # Frontend documentation
│   │
│   ├── public/
│   │   ├── index.html               # HTML entry point
│   │   ├── manifest.json
│   │   └── robots.txt
│   │
│   └── src/
│       ├── App.js                   # Main application component
│       ├── App.css                  # Main styles
│       ├── index.js                 # React entry point
│       ├── index.css                # Global styles
│       ├── setupTests.js
│       ├── reportWebVitals.js
│       │
│       ├── components/              # React components
│       │   ├── Upload.js            # Image upload component
│       │   ├── Upload.css
│       │   ├── Results.js           # Results display component
│       │   ├── Results.css
│       │   ├── History.js           # Analysis history component
│       │   └── History.css
│       │
│       └── services/
│           └── api.js               # API client for backend communication
│
├── dataset/                         # Training data
│   ├── train.csv                    # Training dataset
│   ├── validation.csv               # Validation dataset
│   └── test.csv                     # Test dataset
│
└── model/                           # Trained ML model
    └── model.txt                    # Serialized model file
```

## 📋 Prerequisites

- **Python 3.8+** installed on your system
- **Node.js 14+** and **npm 6+** installed
- **Git** (optional, for cloning the repository)

## 🚀 Installation & Setup

### 1. Clone or Download the Repository

```bash
git clone <repository-url>
cd "IMAGE QUALITY"
```

### 2. Set Up Backend

```bash
cd backend
pip install -r requirements.txt
```

### 3. Set Up Frontend

```bash
cd ../frontend
npm install
```

## ▶️ Running the Application

### Start Backend (Required First)

```bash
cd backend
python main.py
```

- Backend API will be available at: **http://localhost:8000**
- API Documentation: **http://localhost:8000/docs** (Swagger UI)
- Alternative docs: **http://localhost:8000/redoc** (ReDoc)

### Start Frontend (New Terminal)

```bash
cd frontend
npm start
```

- Frontend will be available at: **http://localhost:3000**

---

## 📊 API Endpoints

### Health Check
```
GET /api/health
```
Verifies that the API and model are running correctly.

**Response:**
```json
{
  "status": "healthy",
  "model_loaded": true
}
```

### Analyze Image
```
POST /api/analyze
Content-Type: multipart/form-data

Parameters:
  - file: Image file (JPEG, PNG, etc.)
```

**Response:**
```json
{
  "status": "success",
  "id": 1,
  "analysis": {
    "quality_score": 97.33,
    "quality_label": "GOOD",
    "defect_detected": false,
    "defect_type": "none",
    "confidence": 0.95
  },
  "timestamp": "2024-01-15T10:30:45"
}
```

### Get Analysis History
```
GET /api/history
```

**Response:**
```json
{
  "status": "success",
  "total": 42,
  "results": [
    {
      "id": 42,
      "quality_score": 85.5,
      "quality_label": "GOOD",
      "timestamp": "2024-01-15T10:30:45"
    },
    ...
  ]
}
```

---

## 🎓 Model Training

To train or retrain the model with your dataset:

```bash
python train_model.py
```

This will:
1. Load training data from `dataset/train.csv`
2. Extract features from images
3. Train the ML model
4. Save the trained model to `model/model.txt`

### Testing the Model

```bash
python test_model.py
```

Evaluates model performance on test data.

---

## 🖥️ Frontend Usage

1. Open **http://localhost:3000** in your browser
2. **Upload** an image using the upload component
3. View **quality score**, **defect detection results**, and **confidence level**
4. Check **analysis history** to view all previous analyses

---

## 📝 Configuration

Edit `backend/config.py` to adjust:
- Model path
- Database settings
- API parameters
- Image processing settings

---

## 🐛 Troubleshooting

### Backend won't start
- Ensure Python 3.8+ is installed
- Check that all dependencies are installed: `pip install -r backend/requirements.txt`
- Verify port 8000 is not in use

### Frontend won't start
- Ensure Node.js 14+ is installed
- Clear npm cache: `npm cache clean --force`
- Delete `node_modules` folder and reinstall: `npm install`
- Verify port 3000 is not in use

### Model loading errors
- Ensure `model/model.txt` exists
- Retrain the model: `python train_model.py`

### CORS errors in browser
- Backend CORS is already configured to accept all origins
- Clear browser cache and restart both services

---

## 📚 Additional Resources

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [React Documentation](https://react.dev/)
- [scikit-learn Documentation](https://scikit-learn.org/)
- [OpenCV Documentation](https://docs.opencv.org/)

---

## 📄 License

This project is provided as-is for educational and commercial use.

---

## 🤝 Support

For issues, questions, or improvements, please refer to the individual README files:
- Backend: [backend/README.md](backend/README.md)
- Frontend: [frontend/README.md](frontend/README.md)

---

**Last Updated**: January 2024  
**Version**: 1.0.0
