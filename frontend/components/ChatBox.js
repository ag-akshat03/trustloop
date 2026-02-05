import { useState } from "react";
import axios from "axios";

export default function ChatBox() {
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState("");

  const send = async () => {
    if (!input) return;
    const res = await axios.post("http://localhost:8000/chat", {
      user_id: "demo",
      message: input
    });

    setMessages([...messages, {
      text: input,
      action: res.data.action,
      confidence: res.data.confidence
    }]);

    setInput("");
  };

  return (
    <div style={{ maxWidth: 500, margin: "auto" }}>
      <h1>TRUSTLOOP</h1>
      {messages.map((m, i) => (
        <p key={i}>
          {m.text} → {m.action} ({(m.confidence * 100).toFixed(1)}%)
        </p>
      ))}
      <input value={input} onChange={e => setInput(e.target.value)} />
      <button onClick={send}>Send</button>
    </div>
  );
}
