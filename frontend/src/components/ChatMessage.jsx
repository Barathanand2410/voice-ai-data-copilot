export default function ChatMessage({ role, text }) {
  return (
    <div className={`message ${role}`}>
      <div className="bubble">
        <strong>{role === "user" ? "🧑 You" : "🤖 AI"}</strong>
        <p>{text}</p>
      </div>
    </div>
  );
}