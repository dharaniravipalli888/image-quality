import React, { useState, useRef } from 'react';
import { analyzeImage } from '../services/api';
import './Upload.css';

function Upload({ onSuccess, onError, isLoading, setIsLoading }) {
  const [preview, setPreview] = useState(null);
  const [selectedFile, setSelectedFile] = useState(null);
  const fileInputRef = useRef(null);
  const dropAreaRef = useRef(null);

  const handleFileSelect = (file) => {
    // Validate file type
    const validTypes = ['image/jpeg', 'image/png', 'image/bmp', 'image/gif', 'image/tiff'];

    if (!validTypes.includes(file.type)) {
      onError('Invalid file type. Please upload a JPG, PNG, BMP, GIF, or TIFF image.');
      return;
    }

    // Validate file size (max 10MB)
    if (file.size > 10 * 1024 * 1024) {
      onError('File size exceeds 10MB limit.');
      return;
    }

    setSelectedFile(file);

    // Create preview
    const reader = new FileReader();
    reader.onload = (e) => {
      setPreview(e.target.result);
    };
    reader.readAsDataURL(file);
  };

  const handleDropArea = (e) => {
    e.preventDefault();
    e.stopPropagation();

    if (e.type === 'dragover') {
      dropAreaRef.current?.classList.add('dragover');
    } else if (e.type === 'dragleave') {
      dropAreaRef.current?.classList.remove('dragover');
    } else if (e.type === 'drop') {
      dropAreaRef.current?.classList.remove('dragover');
      const files = e.dataTransfer.files;
      if (files.length > 0) {
        handleFileSelect(files[0]);
      }
    }
  };

  const handleFileInput = (e) => {
    if (e.target.files.length > 0) {
      handleFileSelect(e.target.files[0]);
    }
  };

  const handleAnalyze = async () => {
    if (!selectedFile) {
      onError('Please select an image first.');
      return;
    }

    setIsLoading(true);
    try {
      const result = await analyzeImage(selectedFile);
      onSuccess(result, selectedFile);
    } catch (error) {
      const errorMessage =
        error.detail || error.message || 'Failed to analyze image. Please try again.';
      onError(errorMessage);
    } finally {
      setIsLoading(false);
    }
  };

  const handleClear = () => {
    setSelectedFile(null);
    setPreview(null);
    if (fileInputRef.current) {
      fileInputRef.current.value = '';
    }
  };

  return (
    <div className="upload-container">
      <div
        className="upload-area"
        ref={dropAreaRef}
        onDragOver={handleDropArea}
        onDragLeave={handleDropArea}
        onDrop={handleDropArea}
        onClick={() => fileInputRef.current?.click()}
      >
        <div className="icon">📁</div>
        <p>Drag and drop your image here</p>
        <p style={{ fontSize: '0.9rem', color: '#999' }}>or click to select</p>
        <button className="upload-button" onClick={(e) => {
          e.stopPropagation();
          fileInputRef.current?.click();
        }}>
          Choose Image
        </button>
        <input
          ref={fileInputRef}
          type="file"
          className="upload-input"
          accept="image/*"
          onChange={handleFileInput}
        />
      </div>

      {preview && (
        <div className="image-preview">
          <img src={preview} alt="Preview" />
          <p style={{ marginTop: '15px', color: '#666' }}>
            {selectedFile?.name}
          </p>

          <div style={{ marginTop: '20px', display: 'flex', gap: '10px', justifyContent: 'center' }}>
            <button
              className="upload-button"
              onClick={handleAnalyze}
              disabled={isLoading}
            >
              {isLoading ? (
                <>
                  <span className="loading-spinner"></span>
                  Analyzing...
                </>
              ) : (
                '🔍 Analyze Image'
              )}
            </button>
            <button
              className="upload-button"
              style={{ background: '#999' }}
              onClick={handleClear}
              disabled={isLoading}
            >
              Clear
            </button>
          </div>
        </div>
      )}

      {!preview && (
        <p style={{ textAlign: 'center', marginTop: '20px', color: '#999' }}>
          Supported formats: JPG, PNG, BMP, GIF, TIFF (Max 10MB)
        </p>
      )}
    </div>
  );
}

export default Upload;
