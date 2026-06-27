import React, { useState, useRef, useEffect } from 'react';
import axios from 'axios';
import './App.css';
import ChatMessage from './components/ChatMessage';
import InputBox from './components/InputBox';
import ConfirmationDialog from './components/ConfirmationDialog';
import ResultsPanel from './components/ResultsPanel';

const API_BASE_URL = 'http://localhost:5000';

function App() {
  const [messages, setMessages] = useState([
    {
      id: 'welcome',
      type: 'assistant',
      content: 'Welcome to Productivity Agent! I can help you with slides, calendar, meetings, todos, and data analysis. What would you like to do?',
      timestamp: new Date()
    }
  ]);
  const [input, setInput] = useState('');
  const [loading, setLoading] = useState(false);
  const [sessionId] = useState(`session_${Date.now()}`);
  const [showConfirmation, setShowConfirmation] = useState(false);
  const [pendingAction, setPendingAction] = useState(null);
  const [results, setResults] = useState(null);
  const messagesEndRef = useRef(null);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  const handleSendMessage = async (e) => {
    e.preventDefault();
    if (!input.trim()) return;

    // Add user message
    const userMessage = {
      id: `msg_${Date.now()}`,
      type: 'user',
      content: input,
      timestamp: new Date()
    };

    setMessages(prev => [...prev, userMessage]);
    setInput('');
    setLoading(true);

    try {
      const response = await axios.post(`${API_BASE_URL}/api/chat`, {
        message: input,
        session_id: sessionId
      });

      const assistantMessage = {
        id: `msg_${Date.now()}_resp`,
        type: 'assistant',
        content: response.data.response,
        toolCalls: response.data.tool_calls,
        timestamp: new Date()
      };

      setMessages(prev => [...prev, assistantMessage]);

      if (response.data.tool_calls && response.data.tool_calls.length > 0) {
        setPendingAction(response.data.tool_calls);
      }

      if (response.data.response.includes('confirm')) {
        setShowConfirmation(true);
      }
    } catch (error) {
      console.error('Error:', error);
      const errorMessage = {
        id: `msg_${Date.now()}_error`,
        type: 'assistant',
        content: `Error: ${error.response?.data?.error || error.message}`,
        timestamp: new Date(),
        isError: true
      };
      setMessages(prev => [...prev, errorMessage]);
    } finally {
      setLoading(false);
    }
  };

  const handleConfirm = async (confirmed) => {
    setShowConfirmation(false);
    
    if (confirmed) {
      setLoading(true);
      try {
        const response = await axios.post(`${API_BASE_URL}/api/confirm`, {
          session_id: sessionId,
          confirmation: true
        });

        if (response.data.status === 'confirmed') {
          const confirmMessage = {
            id: `msg_${Date.now()}_confirm`,
            type: 'assistant',
            content: 'Action confirmed! Processing your request...',
            timestamp: new Date()
          };
          setMessages(prev => [...prev, confirmMessage]);
        }
      } catch (error) {
        console.error('Confirmation error:', error);
      } finally {
        setLoading(false);
      }
    } else {
      const cancelMessage = {
        id: `msg_${Date.now()}_cancel`,
        type: 'assistant',
        content: 'Action cancelled. Let me know what else I can help you with.',
        timestamp: new Date()
      };
      setMessages(prev => [...prev, cancelMessage]);
    }
  };

  return (
    <div className="app">
      <header className="app-header">
        <div className="header-content">
          <h1>Productivity Agent</h1>
          <p>Your intelligent work automation assistant</p>
        </div>
      </header>

      <div className="app-container">
        <div className="chat-section">
          <div className="messages-container">
            {messages.map(msg => (
              <ChatMessage key={msg.id} message={msg} />
            ))}
            {loading && (
              <div className="loading-indicator">
                <span className="spinner"></span>
                <p>Thinking...</p>
              </div>
            )}
            <div ref={messagesEndRef} />
          </div>

          <form onSubmit={handleSendMessage} className="input-section">
            <InputBox
              value={input}
              onChange={(e) => setInput(e.target.value)}
              disabled={loading}
              placeholder="Tell me what you want to do... (e.g., 'Create a presentation about AI', 'Add a meeting tomorrow at 2pm')"
            />
          </form>
        </div>

        {results && (
          <ResultsPanel results={results} onClose={() => setResults(null)} />
        )}
      </div>

      {showConfirmation && (
        <ConfirmationDialog
          action={pendingAction}
          onConfirm={() => handleConfirm(true)}
          onCancel={() => handleConfirm(false)}
        />
      )}
    </div>
  );
}

export default App;
