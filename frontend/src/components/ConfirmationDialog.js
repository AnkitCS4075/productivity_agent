import React from 'react';

function ConfirmationDialog({ action, onConfirm, onCancel }) {
  return (
    <div className="confirmation-dialog">
      <div className="dialog-content">
        <h2>⚠️ Confirm Action</h2>
        <p>
          The agent wants to perform the following action. Please review and confirm:
        </p>
        
        {action && action.length > 0 && (
          <div style={{ 
            background: '#f9f9f9', 
            padding: '15px', 
            borderRadius: '8px',
            marginBottom: '20px',
            maxHeight: '200px',
            overflowY: 'auto'
          }}>
            {action.map((act, idx) => (
              <div key={idx} style={{ marginBottom: '10px' }}>
                <strong>{act.tool}</strong>
                <pre style={{ 
                  fontSize: '12px', 
                  background: 'white',
                  padding: '8px',
                  borderRadius: '4px',
                  marginTop: '5px',
                  whiteSpace: 'pre-wrap'
                }}>
                  {JSON.stringify(act.input, null, 2)}
                </pre>
              </div>
            ))}
          </div>
        )}
        
        <div className="dialog-actions">
          <button className="cancel-btn" onClick={onCancel}>
            Cancel
          </button>
          <button className="confirm-btn" onClick={onConfirm}>
            Confirm
          </button>
        </div>
      </div>
    </div>
  );
}

export default ConfirmationDialog;
