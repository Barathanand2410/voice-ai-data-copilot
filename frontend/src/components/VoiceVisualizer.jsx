export default function VoiceVisualizer({ recording }) {
  return (
    <div className="voice-container">
      {recording && (
        <div className="voice-wave">
          <span></span>
          <span></span>
          <span></span>
          <span></span>
        </div>
      )}
    </div>
  );
}