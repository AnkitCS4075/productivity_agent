import React from 'react';

function ChatMessage({ message }) {
  return (
    <div className={`message ${message.type}`}>
      <div className={`message-content ${message.isError ? 'error' : ''}`}>
        <p>{message.content}</p>
        
        {message.toolCalls && message.toolCalls.length > 0 && (
          <div style={{ marginTop: '10px', fontSize: '12px', opacity: 0.8 }}>
            <strong>Actions:</strong>
            {message.toolCalls.map((call, idx) => (
              <div key={idx} style={{ marginTop: '5px' }}>
                • {call.tool}: {JSON.stringify(call.input).substring(0, 50)}...
              </div>
            ))}
          </div>
        )}
        
        <div className="message-timestamp">
          {message.timestamp.toLocaleTimeString()}
        </div>
      </div>
    </div>
  );
}

export default ChatMessage;
