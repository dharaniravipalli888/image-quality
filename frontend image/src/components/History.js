import React, { useState, useEffect } from 'react';
import { getHistory, getAnalysis } from '../services/api';
import './History.css';

function History({ onSelectAnalysis }) {
  const [history, setHistory] = useState([]);
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState(null);
  const [selectedAnalysisId, setSelectedAnalysisId] = useState(null);

  useEffect(() => {
    fetchHistory();
  }, []);

  const fetchHistory = async () => {
    setIsLoading(true);
    setError(null);
    try {
      const response = await getHistory(0, 50);
      setHistory(response.items || []);
    } catch (err) {
      setError('Failed to load history. Please try again.');
      console.error(err);
    } finally {
      setIsLoading(false);
    }
  };

  const handleSelectAnalysis = async (analysisId) => {
    setSelectedAnalysisId(analysisId);
    try {
      const response = await getAnalysis(analysisId);
      onSelectAnalysis(response);
    } catch (err) {
      setError('Failed to load analysis details.');
      console.error(err);
    }
  };

  const getQualityBadgeClass = (label) => {
    switch (label) {
      case 'GOOD':
        return 'badge-good';
      case 'DEGRADED':
        return 'badge-degraded';
      case 'POTENTIALLY_DEFECTIVE':
        return 'badge-defective';
      default:
        return 'badge-good';
    }
  };

  return (
    <div className="history-container">
      <div style={{ marginBottom: '20px', display: 'flex', gap: '10px' }}>
        <button className="upload-button" onClick={fetchHistory} disabled={isLoading}>
          🔄 Refresh History
        </button>
        {isLoading && <span className="loading-spinner"></span>}
      </div>

      {error && (
        <div className="error-message">
          <strong>Error:</strong> {error}
        </div>
      )}

      {history.length === 0 && !isLoading ? (
        <div className="empty-message">
          No analyses yet. Start by uploading an image!
        </div>
      ) : (
        <table className="history-table">
          <thead>
            <tr>
              <th>ID</th>
              <th>Filename</th>
              <th>Quality</th>
              <th>Score</th>
              <th>Date & Time</th>
              <th>Action</th>
            </tr>
          </thead>
          <tbody>
            {history.map((item) => (
              <tr key={item.id}>
                <td className="history-row-id">{item.id}</td>
                <td>{item.image_filename}</td>
                <td>
                  <span className={`quality-label-badge ${getQualityBadgeClass(item.quality_label)}`}>
                    {item.quality_label.replace(/_/g, ' ')}
                  </span>
                </td>
                <td className="quality-score-cell">{Math.round(item.quality_score)}</td>
                <td>{new Date(item.timestamp).toLocaleString()}</td>
                <td>
                  <button
                    className="upload-button"
                    onClick={() => handleSelectAnalysis(item.id)}
                    disabled={isLoading}
                    style={{ padding: '6px 12px', fontSize: '0.9rem' }}
                  >
                    View
                  </button>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      )}
    </div>
  );
}

export default History;
