import React from 'react';
import './Results.css';

function Results({ result, file, onNewAnalysis }) {
  if (!result || !result.analysis) {
    return <div className="results-container">No analysis data available</div>;
  }

  const { analysis } = result;
  const qualityScore = Math.round(analysis.quality_score);
  const qualityLabel = analysis.quality_label;
  const confidence = analysis.confidence || {};
  const issues = analysis.detected_issues || [];
  const stats = analysis.image_statistics || {};

  // Determine color based on quality label
  const getQualityColor = () => {
    switch (qualityLabel) {
      case 'GOOD':
        return 'linear-gradient(135deg, #4caf50 0%, #45a049 100%)';
      case 'DEGRADED':
        return 'linear-gradient(135deg, #ff9800 0%, #e68900 100%)';
      case 'POTENTIALLY_DEFECTIVE':
        return 'linear-gradient(135deg, #f44336 0%, #da190b 100%)';
      default:
        return 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)';
    }
  };

  const getIssueSeverityColor = (severity) => {
    switch (severity) {
      case 'high':
        return 'severity-high';
      case 'medium':
        return 'severity-medium';
      case 'low':
        return 'severity-low';
      default:
        return 'severity-low';
    }
  };

  return (
    <div className="results-container">
      <div style={{ marginBottom: '30px', textAlign: 'center' }}>
        <button
          className="upload-button"
          onClick={onNewAnalysis}
        >
          ➕ New Analysis
        </button>
      </div>

      {/* Quality Score and Label */}
      <div className="results-grid">
        <div className="result-card" style={{ background: getQualityColor() }}>
          <h3>Quality Score</h3>
          <div className="value">{qualityScore}</div>
          <p style={{ marginTop: '10px', opacity: 0.9 }}>out of 100</p>
        </div>

        <div className="result-card" style={{ background: getQualityColor() }}>
          <h3>Quality Status</h3>
          <div className="value" style={{ fontSize: '2rem' }}>
            {qualityLabel === 'GOOD' && '✓'}
            {qualityLabel === 'DEGRADED' && '⚠'}
            {qualityLabel === 'POTENTIALLY_DEFECTIVE' && '✗'}
          </div>
          <p style={{ marginTop: '10px', fontSize: '1.2rem' }}>
            {qualityLabel.replace(/_/g, ' ')}
          </p>
        </div>

        <div className="result-card quality-score" style={{ background: getQualityColor() }}>
          <h3>Processing Time</h3>
          <div className="value">{Math.round(analysis.processing_time_ms)}ms</div>
        </div>
      </div>

      {/* Confidence Scores */}
      <div className="confidence-section">
        <h3>🎯 Confidence Breakdown</h3>
        {['GOOD', 'DEGRADED', 'POTENTIALLY_DEFECTIVE'].map((label) => {
          const confValue = confidence[label] || 0;
          const percentage = Math.round(confValue * 100);

          return (
            <div key={label} className="confidence-item">
              <div className="confidence-label">{label}</div>
              <div className="confidence-bar">
                <div
                  className="confidence-fill"
                  style={{ width: `${percentage}%` }}
                >
                  {percentage}%
                </div>
              </div>
            </div>
          );
        })}
      </div>

      {/* Issues */}
      <div className="issues-section">
        <h3>🔍 Detected Issues</h3>
        {issues.length > 0 ? (
          issues.map((issue, idx) => (
            <div key={idx} className="issue-item">
              <div className="issue-header">
                <span className="issue-type">{issue.type}</span>
                <span className={`issue-severity ${getIssueSeverityColor(issue.severity)}`}>
                  {issue.severity.toUpperCase()}
                </span>
              </div>
              <div className="issue-confidence">
                Confidence: {Math.round(issue.confidence * 100)}%
              </div>
            </div>
          ))
        ) : (
          <div className="no-issues">✓ No quality issues detected!</div>
        )}
      </div>

      {/* Image Statistics */}
      <div className="features-section">
        <h3>📊 Image Statistics</h3>
        <div className="features-grid">
          {Object.entries(stats).map(([key, value]) => (
            <div key={key} className="feature-item">
              <div className="feature-name">{key}</div>
              <div className="feature-value">
                {typeof value === 'number' ? value.toFixed(2) : value}
              </div>
            </div>
          ))}
        </div>
      </div>

      {/* Image Preview */}
      {file && (
        <div style={{ marginTop: '30px', textAlign: 'center', paddingTop: '20px', borderTop: '1px solid #eee' }}>
          <h3 style={{ color: '#333', marginBottom: '15px' }}>📷 Analyzed Image</h3>
          <img
            src={URL.createObjectURL(file)}
            alt="Analyzed"
            style={{
              maxWidth: '400px',
              maxHeight: '400px',
              borderRadius: '8px',
              boxShadow: '0 10px 30px rgba(0, 0, 0, 0.2)',
            }}
          />
          <p style={{ marginTop: '10px', color: '#666' }}>{file.name}</p>
        </div>
      )}

      {/* Metadata */}
      <div style={{ marginTop: '30px', paddingTop: '20px', borderTop: '1px solid #eee', textAlign: 'center', color: '#999', fontSize: '0.9rem' }}>
        <p>Analysis ID: {result.id}</p>
        <p>Timestamp: {new Date(result.timestamp).toLocaleString()}</p>
      </div>
    </div>
  );
}

export default Results;
