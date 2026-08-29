# React Frontend - Image Quality Analyzer

## Project Structure

```
frontend/
├── public/
├── src/
│   ├── components/
│   │   ├── Upload.js           # Image upload component
│   │   ├── Upload.css
│   │   ├── Results.js          # Results display component
│   │   ├── Results.css
│   │   ├── History.js          # Analysis history component
│   │   └── History.css
│   ├── services/
│   │   └── api.js              # API calls to backend
│   ├── App.js                  # Main app component
│   ├── App.css
│   ├── index.js
│   └── index.css               # Global styles
├── package.json
├── .env                        # Environment variables
└── README.md
```

## Setup Instructions

### 1. Install Dependencies

```bash
cd frontend
npm install
```

### 2. Install Axios (for API calls)

```bash
npm install axios
```

### 3. Configure Backend URL

Edit `.env` file and set your backend URL:

```
REACT_APP_API_URL=http://localhost:8000/api
```

For production:
```
REACT_APP_API_URL=https://your-backend-domain.com/api
```

### 4. Run Development Server

```bash
npm start
```

The app will run on `http://localhost:3000`

## Features

### 📤 Upload & Analyze
- Drag and drop image upload
- File type validation (JPG, PNG, BMP, GIF, TIFF)
- File size validation (max 10MB)
- Image preview before analysis
- Real-time loading indicator

### 📊 Results Display
- Quality score (0-100)
- Quality label (GOOD, DEGRADED, POTENTIALLY_DEFECTIVE)
- Confidence breakdown for each class
- Detected issues with severity levels
- 11 image statistics displayed
- Processing time
- Analysis ID and timestamp

### 📋 History
- View all past analyses
- Paginated table (50 results per page)
- Click to view full analysis details
- Quality label badges with color coding
- Refresh history button

## Components

### Upload.js
Handles image upload with:
- Drag and drop support
- File input click handler
- Preview display
- Validation (file type, size)
- Loading state during analysis

### Results.js
Displays analysis results:
- Quality cards with gradient colors
- Confidence breakdown with visual bars
- Issue detection list
- Image statistics in grid
- Original image preview

### History.js
Shows analysis history:
- Table with sorting
- Quality badges
- Quality scores
- Timestamps
- "View" button to see full details

### api.js
Service layer for backend communication:
- `healthCheck()` - Check if backend is running
- `analyzeImage(file)` - Upload image and get analysis
- `getHistory(skip, limit)` - Get paginated history
- `getAnalysis(id)` - Get specific analysis details

## Environment Variables

```
REACT_APP_API_URL=http://localhost:8000/api  # Backend API URL
```

## Build for Production

```bash
npm run build
```

Creates optimized production build in `build/` folder.

## Testing

```bash
npm test
```

## Available Scripts

- `npm start` - Run development server
- `npm run build` - Build for production
- `npm test` - Run tests
- `npm run eject` - Eject from Create React App (irreversible)

