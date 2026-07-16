import { useState } from "react";
import axios from "axios";
import Header from "./components/Header";
import "./App.css";

function App() {
  const [message, setMessage] = useState("");
  const [messages, setMessages] = useState([]);
  const [loading, setLoading] = useState(false);

  const sendMessage = async () => {
    const currentMessage = message.trim();

    if (!currentMessage) return;

    // Add user message
    setMessages((prev) => [
      ...prev,
      {
        sender: "user",
        text: currentMessage,
      },
    ]);

    setMessage("");
    setLoading(true);

    try {
      console.log("Sending:", currentMessage);

      const res = await axios.post(
        "http://127.0.0.1:8000/chat",
        {
          message: currentMessage,
        }
      );

      console.log("Received:", res.data);

      setMessages((prev) => [
        ...prev,
        {
          sender: "bot",
          text: res.data.response,
          needsHuman: res.data.needsHuman,
          summary: res.data.summary,
        },
      ]);
    } catch (error) {
      console.error(error);

      setMessages((prev) => [
        ...prev,
        {
          sender: "bot",
          text: "⚠️ Unable to connect to the server.",
        },
      ]);
    } finally {
      setLoading(false);
    }
  };

  const handleKeyDown = (e) => {
    if (e.key === "Enter") {
      sendMessage();
    }
  };

  return (
    <div className="app">
      <Header />

      <div className="chat-box">

        {messages.length === 0 && (
          <div className="welcome">
            <h2>👋 Welcome!</h2>

            <p>
              I'm your AI Support Copilot.
            </p>

            <br />

            <p>Try asking:</p>

            <ul>
              <li>📥 Can I download videos?</li>
              <li>🔑 How do I reset my password?</li>
              <li>🎓 Do you offer certificates?</li>
              <li>📱 Can I access courses offline?</li>
            </ul>
          </div>
        )}

        {messages.map((msg, index) => (
          <div
            key={index}
            className={
              msg.sender === "user"
                ? "message user-message"
                : "message bot-message"
            }
          >
            <div className="message-header">
              {msg.sender === "user"
                ? "👤 You"
                : "🤖 AI Assistant"}
            </div>

            <div className="message-text">
              {msg.text}
            </div>

            {msg.needsHuman && (
              <div className="summary-card">
                <h4>📌 Escalation Summary</h4>

                <p>{msg.summary}</p>
              </div>
            )}
          </div>
        ))}

        {loading && (
          <div className="typing">
            🤖 AI is typing...
          </div>
        )}

      </div>

      <div className="input-area">

        <input
          type="text"
          placeholder="Ask me anything..."
          value={message}
          onChange={(e) => setMessage(e.target.value)}
          onKeyDown={handleKeyDown}
        />

        <button
          onClick={sendMessage}
          disabled={loading}
        >
          {loading ? "..." : "Send"}
        </button>

      </div>
    </div>
  );
}

export default App;