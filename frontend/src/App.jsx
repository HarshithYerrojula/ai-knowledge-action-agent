import { useState } from "react";
import ReactMarkdown from "react-markdown";
import "./App.css";

function App() {
  const [message, setMessage] = useState("");
  const [messages, setMessages] = useState([]);
  const [loading, setLoading] = useState(false);

  async function sendMessage(text = message) {
    const userMessage = text.trim();

    if (!userMessage || loading) {
      return;
    }

    setMessage("");

    // Add user message immediately
    setMessages((previous) => [
      ...previous,
      {
        role: "user",
        content: userMessage,
      },
    ]);

    setLoading(true);

    try {
      const response = await fetch("http://127.0.0.1:8000/chat", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          message: userMessage,
        }),
      });

      if (!response.ok) {
        throw new Error("Backend request failed");
      }

      const data = await response.json();

      setMessages((previous) => [
        ...previous,
        {
          role: "assistant",
          content: data.answer,
        },
      ]);
    } catch (error) {
      console.error(error);

      setMessages((previous) => [
        ...previous,
        {
          role: "assistant",
          content:
            "Sorry, I couldn't connect to the backend. Please make sure the FastAPI server is running.",
        },
      ]);
    } finally {
      setLoading(false);
    }
  }

  function handleKeyDown(event) {
    if (event.key === "Enter" && !event.shiftKey) {
      event.preventDefault();
      sendMessage();
    }
  }

  function clearChat() {
    setMessages([]);
  }

  const examples = [
    "What programming languages does Harshith know?",
    "What projects has Harshith built?",
    "What is the information of employee E101?",
    "Show me all Engineering employees",
  ];

  return (
    <div className="app">

      {/* ================= HEADER ================= */}

      <header className="header">

        <div className="brand">

          <div className="logo">
            AI
          </div>

          <div>
            <h1>AI Knowledge & Action Agent</h1>
            <p>
              Ask questions. Search knowledge. Take actions.
            </p>
          </div>

        </div>

        {messages.length > 0 && (
          <button
            className="clear-button"
            onClick={clearChat}
          >
            New Chat
          </button>
        )}

      </header>


      {/* ================= CHAT AREA ================= */}

      <main className="chat-container">

        {messages.length === 0 ? (

          /* -------- WELCOME SCREEN -------- */

          <div className="welcome">

            <div className="welcome-icon">
              ✦
            </div>

            <h2>
              How can I help you?
            </h2>

            <p>
              Ask me about your documents, employees,
              projects, or other connected knowledge.
            </p>


            <div className="examples">

              {examples.map((example, index) => (

                <button
                  key={index}
                  onClick={() => sendMessage(example)}
                >

                  <span className="example-icon">
                    {index === 0 && "⌘"}
                    {index === 1 && "◈"}
                    {index === 2 && "👤"}
                    {index === 3 && "▦"}
                  </span>

                  <span>
                    {example}
                  </span>

                  <span className="arrow">
                    →
                  </span>

                </button>

              ))}

            </div>

          </div>

        ) : (

          /* -------- MESSAGE LIST -------- */

          <div className="messages">

            {messages.map((msg, index) => (

              <div
                key={index}
                className={`message-row ${msg.role}`}
              >

                {msg.role === "assistant" && (
                  <div className="avatar assistant-avatar">
                    AI
                  </div>
                )}

                <div className={`message ${msg.role}`}>

                  <div className="message-label">
                    {msg.role === "user" ? "You" : "AI Agent"}
                  </div>

                  <div className="message-content">

                    {msg.role === "assistant" ? (
                      <ReactMarkdown>
                        {msg.content}
                      </ReactMarkdown>
                    ) : (
                      msg.content
                    )}

                  </div>

                </div>

                {msg.role === "user" && (
                  <div className="avatar user-avatar">
                    H
                  </div>
                )}

              </div>

            ))}


            {/* Loading */}

            {loading && (

              <div className="message-row assistant">

                <div className="avatar assistant-avatar">
                  AI
                </div>

                <div className="message assistant">

                  <div className="message-label">
                    AI Agent
                  </div>

                  <div className="typing">

                    <span></span>
                    <span></span>
                    <span></span>

                    <span className="thinking">
                      Thinking...
                    </span>

                  </div>

                </div>

              </div>

            )}

          </div>

        )}

      </main>


      {/* ================= INPUT ================= */}

      <div className="input-wrapper">

        <div className="input-container">

          <input
            type="text"
            placeholder="Ask anything..."
            value={message}
            onChange={(event) => setMessage(event.target.value)}
            onKeyDown={handleKeyDown}
            disabled={loading}
          />

          <button
            className="send-button"
            onClick={() => sendMessage()}
            disabled={!message.trim() || loading}
          >

            {loading ? (
              <span className="spinner"></span>
            ) : (
              "↑"
            )}

          </button>

        </div>

        <div className="input-hint">
          Press Enter to send
        </div>

      </div>

    </div>
  );
}

export default App;