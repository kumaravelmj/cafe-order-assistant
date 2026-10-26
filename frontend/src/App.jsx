import { useState, useRef, useEffect } from "react";

const API_URL = import.meta.env.VITE_API_URL || "http://localhost:8090";

function makeThreadId() {
  return "web-" + Math.random().toString(36).slice(2) + Date.now();
}

export default function App() {
  const [messages, setMessages] = useState([
    {
      role: "assistant",
      text: "Hi, welcome to Bean & Brew ☕ Ask me about our menu, prices, or place an order!",
    },
  ]);
  const [input, setInput] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const threadId = useRef(makeThreadId());
  const bottomRef = useRef(null);

  useEffect(() => {
    bottomRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages, loading]);

  async function sendMessage(e) {
    e.preventDefault();
    const text = input.trim();
    if (!text || loading) return;

    setMessages((prev) => [...prev, { role: "user", text }]);
    setInput("");
    setLoading(true);
    setError(null);

    try {
      const res = await fetch(`${API_URL}/api/v1/chat`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          message: text,
          unique_id: threadId.current,
        }),
      });

      const data = await res.json();

      if (!res.ok || data.success === false) {
        const errMsg = data.error_message || "Something went wrong. Please try again.";
        setError(errMsg);
        setMessages((prev) => [
          ...prev,
          { role: "assistant", text: `Sorry, ${errMsg.toLowerCase()}` },
        ]);
      } else {
        setMessages((prev) => [
          ...prev,
          { role: "assistant", text: data.response },
        ]);
      }
    } catch (err) {
      setError("Could not reach the server. Is the backend running?");
      setMessages((prev) => [
        ...prev,
        {
          role: "assistant",
          text: "I'm having trouble connecting right now. Please check back in a moment.",
        },
      ]);
    } finally {
      setLoading(false);
    }
  }

  function startNewChat() {
    threadId.current = makeThreadId();
    setMessages([
      {
        role: "assistant",
        text: "New chat started! What can I get for you today?",
      },
    ]);
    setError(null);
  }

  return (
    <div style={styles.page}>
      <div style={styles.chatCard}>
        <header style={styles.header}>
          <div>
            <div style={styles.title}>☕ Bean & Brew</div>
            <div style={styles.subtitle}>AI café assistant</div>
          </div>
          <button style={styles.newChatBtn} onClick={startNewChat}>
            New chat
          </button>
        </header>

        <div style={styles.messages}>
          {messages.map((m, i) => (
            <div
              key={i}
              style={{
                ...styles.bubbleRow,
                justifyContent: m.role === "user" ? "flex-end" : "flex-start",
              }}
            >
              <div
                style={{
                  ...styles.bubble,
                  ...(m.role === "user" ? styles.userBubble : styles.botBubble),
                }}
              >
                {m.text}
              </div>
            </div>
          ))}

          {loading && (
            <div style={{ ...styles.bubbleRow, justifyContent: "flex-start" }}>
              <div style={{ ...styles.bubble, ...styles.botBubble }}>
                <TypingDots />
              </div>
            </div>
          )}

          <div ref={bottomRef} />
        </div>

        {error && <div style={styles.errorBanner}>{error}</div>}

        <form style={styles.inputRow} onSubmit={sendMessage}>
          <input
            style={styles.input}
            value={input}
            onChange={(e) => setInput(e.target.value)}
            placeholder="Ask about the menu, or place an order..."
            disabled={loading}
          />
          <button
            style={{
              ...styles.sendBtn,
              opacity: loading || !input.trim() ? 0.5 : 1,
            }}
            type="submit"
            disabled={loading || !input.trim()}
          >
            Send
          </button>
        </form>
      </div>
    </div>
  );
}

function TypingDots() {
  return (
    <span style={{ display: "inline-flex", gap: 4 }}>
      <Dot delay="0s" />
      <Dot delay="0.15s" />
      <Dot delay="0.3s" />
    </span>
  );
}

function Dot({ delay }) {
  return (
    <span
      className="typing-dot"
      style={{ animationDelay: delay }}
    />
  );
}

const styles = {
  page: {
    minHeight: "100vh",
    width: "100%",
    display: "flex",
    alignItems: "center",
    justifyContent: "center",
    background: "linear-gradient(135deg, #3c2415 0%, #6b4226 100%)",
    fontFamily: "'Segoe UI', system-ui, -apple-system, sans-serif",
    padding: 16,
    boxSizing: "border-box",
  },
  chatCard: {
    width: "100%",
    maxWidth: 480,
    height: "min(720px, 90vh)",
    background: "#fdf6ec",
    borderRadius: 16,
    boxShadow: "0 20px 60px rgba(0,0,0,0.35)",
    display: "flex",
    flexDirection: "column",
    overflow: "hidden",
  },
  header: {
    background: "#3c2415",
    color: "#fdf6ec",
    padding: "16px 20px",
    display: "flex",
    alignItems: "center",
    justifyContent: "space-between",
  },
  title: { fontSize: 18, fontWeight: 700 },
  subtitle: { fontSize: 12, opacity: 0.75, marginTop: 2 },
  newChatBtn: {
    background: "transparent",
    border: "1px solid rgba(253,246,236,0.4)",
    color: "#fdf6ec",
    borderRadius: 8,
    padding: "6px 10px",
    fontSize: 12,
    cursor: "pointer",
  },
  messages: {
    flex: 1,
    overflowY: "auto",
    padding: "16px",
    display: "flex",
    flexDirection: "column",
    gap: 10,
  },
  bubbleRow: { display: "flex", width: "100%" },
  bubble: {
    maxWidth: "78%",
    padding: "10px 14px",
    borderRadius: 14,
    fontSize: 14,
    lineHeight: 1.45,
    whiteSpace: "pre-wrap",
  },
  userBubble: {
    background: "#6b4226",
    color: "#fdf6ec",
    borderBottomRightRadius: 4,
  },
  botBubble: {
    background: "#fff",
    color: "#3c2415",
    border: "1px solid #eadfce",
    borderBottomLeftRadius: 4,
  },
  errorBanner: {
    background: "#fdecea",
    color: "#a33a2f",
    fontSize: 12,
    padding: "6px 16px",
  },
  inputRow: {
    display: "flex",
    gap: 8,
    padding: 12,
    borderTop: "1px solid #eadfce",
    background: "#fff",
  },
  input: {
    flex: 1,
    padding: "10px 14px",
    borderRadius: 10,
    border: "1px solid #d9cdb8",
    fontSize: 14,
    outline: "none",
  },
  sendBtn: {
    background: "#3c2415",
    color: "#fdf6ec",
    border: "none",
    borderRadius: 10,
    padding: "0 18px",
    fontSize: 14,
    fontWeight: 600,
    cursor: "pointer",
  },
};
