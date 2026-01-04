import { useState, useEffect, useRef } from 'react';
import axios from 'axios';

const API_URL = "http://localhost:8000/api";

export default function Assistant({ refreshList }) {
  const [messages, setMessages] = useState([
    { role: 'assistant', text: 'Hello! I am your Smart Grocery Assistant. Tell me what to buy or ask for predictions.' }
  ]);
  const [input, setInput] = useState('');
  const messagesEndRef = useRef(null);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: "smooth" });
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  const sendMessage = async () => {
    if (!input.trim()) return;

    const userMsg = { role: 'user', text: input };
    setMessages(prev => [...prev, userMsg]);
    setInput('');

    try {
      const res = await axios.post(`${API_URL}/chat`, { message: input });
      const botMsg = { role: 'assistant', text: res.data.reply };
      setMessages(prev => [...prev, botMsg]);

      // Refresh list in parent
      refreshList();
    } catch (err) {
      const errorMsg = { role: 'assistant', text: "Sorry, I couldn't reach the server." };
      setMessages(prev => [...prev, errorMsg]);
    }
  };

  const handleKeyPress = (e) => {
    if (e.key === 'Enter') {
      sendMessage();
    }
  };

  return (
    <div className="card-panel assistant-panel">
      <h2>💬 Assistant</h2>
      <div className="chat-area">
        <div className="messages-list">
          {messages.map((msg, idx) => (
            <div key={idx} className={`message ${msg.role}`}>
              {msg.text.split('\n').map((line, i) => (
                <div key={i}>{line}</div>
              ))}
            </div>
          ))}
          <div ref={messagesEndRef} />
        </div>
      </div>

      <div className="chat-input-area">
        <input
          type="text"
          value={input}
          onChange={(e) => setInput(e.target.value)}
          onKeyPress={handleKeyPress}
          placeholder="Command..."
        />
        <button onClick={sendMessage}>➤</button>
      </div>
    </div>
  );
}
