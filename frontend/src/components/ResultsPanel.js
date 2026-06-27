import React from 'react';
import { MdClose } from 'react-icons/md';

function ResultsPanel({ results, onClose }) {
  return (
    <div className="results-panel">
      <div className="results-header">
        <h3>📊 Results</h3>
        <button className="close-btn" onClick={onClose}>
          <MdClose />
        </button>
      </div>
      <div className="results-content">
        {results && typeof results === 'object' ? (
          Object.entries(results).map(([key, value]) => (
            <div key={key} className="result-item">
              <div className="result-item-title">{key}</div>
              <div className="result-item-value">
                {typeof value === 'object' ? JSON.stringify(value, null, 2) : String(value)}
              </div>
            </div>
          ))
        ) : (
          <div className="result-item">
            <div className="result-item-value">{String(results)}</div>
          </div>
        )}
      </div>
    </div>
  );
}

export default ResultsPanel;
