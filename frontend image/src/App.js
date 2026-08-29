import React, { useState } from 'react';
import './App.css';
import Upload from './components/Upload';
import Results from './components/Results';
import History from './components/History';

function App() {
  const [currentPage, setCurrentPage] = useState('upload');
  const [analysisResult, setAnalysisResult] = useState(null);
  const [selectedFile, setSelectedFile] = useState(null);
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState(null);

  const handleAnalysisSuccess = (result, file) => {
    setAnalysisResult(result);
    setSelectedFile(file);
    setCurrentPage('results');
    setError(null);
  };

  const handleError = (errorMessage) => {
    setError(errorMessage);
  };

  const handleNewAnalysis = () => {
    setAnalysisResult(null);
    setSelectedFile(null);
    setError(null);
    setCurrentPage('upload');
  };

  return (
    <div className="app-container">
      <div className="header">
        <h1>📸 Image Quality Analyzer</h1>
        <p>Detect image defects and quality issues instantly</p>
      </div>

      <div className="nav-tabs">
        <button
          className={currentPage === 'upload' ? 'active' : ''}
          onClick={() => {
            setCurrentPage('upload');
            setError(null);
          }}
        >
          📤 Upload & Analyze
        </button>
        <button
          className={currentPage === 'results' ? 'active' : ''}
          onClick={() => setCurrentPage('results')}
          disabled={!analysisResult}
        >
          📊 Results
        </button>
        <button
          className={currentPage === 'history' ? 'active' : ''}
          onClick={() => setCurrentPage('history')}
        >
          📋 History
        </button>
      </div>

      {error && (
        <div className="error-message">
          <strong>Error:</strong> {error}
        </div>
      )}

      {currentPage === 'upload' && (
        <Upload
          onSuccess={handleAnalysisSuccess}
          onError={handleError}
          isLoading={isLoading}
          setIsLoading={setIsLoading}
        />
      )}

      {currentPage === 'results' && analysisResult && (
        <Results
          result={analysisResult}
          file={selectedFile}
          onNewAnalysis={handleNewAnalysis}
        />
      )}

      {currentPage === 'history' && (
        <History
          onSelectAnalysis={(result) => {
            setAnalysisResult(result);
            setCurrentPage('results');
          }}
        />
      )}
    </div>
  );
}

export default App;
