import { useEffect, useRef, useState } from "react";
import axios from "axios";
import "./App.css";

function App() {
  const [query, setQuery] = useState("");
  const [response, setResponse] = useState(null);
  const [history, setHistory] = useState([]);
  const [loading, setLoading] = useState(false);
  const [listening, setListening] = useState(false);

  const mediaRecorderRef = useRef(null);
  const audioChunksRef = useRef([]);

  const API_BASE = "http://127.0.0.1:8000";

  // ==========================================
  // LOAD HISTORY
  // ==========================================
  const loadHistory = async () => {
    try {
      const res = await axios.get(`${API_BASE}/history`);
      setHistory(res.data.history || []);
    } catch (error) {
      console.error(error);
    }
  };

  useEffect(() => {
    loadHistory();
  }, []);

  // ==========================================
  // TEXT SEARCH
  // ==========================================
  const handleSearch = async () => {
    if (!query.trim()) return;

    setLoading(true);

    try {
      const res = await axios.post(`${API_BASE}/query/text`, {
        query: query,
      });

      setResponse(res.data);

      loadHistory();
    } catch (error) {
      console.error(error);
    }

    setLoading(false);
  };

  // ==========================================
  // START VOICE
  // ==========================================
  const startRecording = async () => {
    try {
      const stream = await navigator.mediaDevices.getUserMedia({
        audio: true,
      });

      const mediaRecorder = new MediaRecorder(stream);

      mediaRecorderRef.current = mediaRecorder;

      audioChunksRef.current = [];

      mediaRecorder.ondataavailable = (event) => {
        audioChunksRef.current.push(event.data);
      };

      mediaRecorder.onstop = async () => {
        const audioBlob = new Blob(audioChunksRef.current, {
          type: "audio/wav",
        });

        const formData = new FormData();

        formData.append("file", audioBlob, "voice.wav");

        setLoading(true);

        try {
          const res = await axios.post(
            `${API_BASE}/query/audio`,
            formData,
            {
              headers: {
                "Content-Type": "multipart/form-data",
              },
            }
          );

          setResponse(res.data);

          loadHistory();
        } catch (error) {
          console.error(error);
        }

        setLoading(false);
      };

      mediaRecorder.start();

      setListening(true);

      // AUTO STOP AFTER 5 SEC
      setTimeout(() => {
        mediaRecorder.stop();
        setListening(false);
      }, 5000);
    } catch (error) {
      console.error(error);
    }
  };

  // ==========================================
  // DELETE HISTORY
  // ==========================================
  const deleteHistory = async (id) => {
    try {
      await axios.delete(`${API_BASE}/history/${id}`);
      loadHistory();
    } catch (error) {
      console.error(error);
    }
  };

  // ==========================================
  // CLEAR HISTORY
  // ==========================================
  const clearHistory = async () => {
    try {
      await axios.delete(`${API_BASE}/history`);
      loadHistory();
    } catch (error) {
      console.error(error);
    }
  };

  // ==========================================
  // CSV UPLOAD
  // ==========================================
  const handleFileUpload = async (e) => {
    const file = e.target.files[0];

    if (!file) return;

    const formData = new FormData();

    formData.append("file", file);

    try {
      const res = await axios.post(
        `${API_BASE}/upload-csv`,
        formData,
        {
          headers: {
            "Content-Type": "multipart/form-data",
          },
        }
      );

      alert(res.data.message);
    } catch (error) {
      console.error(error);
      alert("Upload failed");
    }
  };

  return (
    <div className="app">
      {/* SIDEBAR */}
      <div className="sidebar">
        <div>
          <div className="logo">AI Copilot</div>

          <label className="upload-btn">
            Upload CSV
            <input
              type="file"
              accept=".csv"
              onChange={handleFileUpload}
              hidden
            />
          </label>

          <div className="history-title">History</div>

          <div className="history-list">
            {history.map((item) => (
              <div key={item.id} className="history-item">
                <span>{item.query}</span>

                <button
                  className="delete-btn"
                  onClick={() => deleteHistory(item.id)}
                >
                  ✕
                </button>
              </div>
            ))}
          </div>
        </div>

        <button className="clear-btn" onClick={clearHistory}>
          Clear History
        </button>
      </div>

      {/* MAIN */}
      <div className="main">
        {/* HEADER */}
        <div className="header">
          <h1>Voice AI Data Copilot</h1>

          <p>Conversational AI SQL Assistant</p>
        </div>

        {/* SUGGESTIONS */}
        <div className="suggestions">
          <button onClick={() => setQuery("Show all employees")}>
            Show all employees
          </button>

          <button onClick={() => setQuery("Show Bangalore employees")}>
            Bangalore employees
          </button>

          <button onClick={() => setQuery("Count employees")}>
            Count employees
          </button>

          <button onClick={() => setQuery("Highest salary employee")}>
            Highest salary
          </button>
        </div>

        {/* INPUT */}
        <div className="search-box">
          <input
            type="text"
            placeholder="Ask your database anything..."
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            onKeyDown={(e) => e.key === "Enter" && handleSearch()}
          />

          <button onClick={handleSearch}>
            {loading ? "..." : "Search"}
          </button>

          <button className="mic-btn" onClick={startRecording}>
            🎤
          </button>
        </div>

        {/* LISTENING */}
        {listening && (
          <div className="listening">
            🎙 Listening...
          </div>
        )}

        {/* RESPONSE */}
        {response && (
          <div className="response-card">
            <h2>🤖 AI Response</h2>

            <div className="response-block">
              <strong>Status:</strong> {response.status}
            </div>

            <div className="response-block">
              <strong>Message:</strong> {response.message}
            </div>

            <div className="response-block">
              <strong>Transcript:</strong> {response.transcript}
            </div>

            <div className="response-block">
              <strong>🧠 Generated SQL</strong>

              <pre>{response.sql}</pre>
            </div>

            <div className="response-block">
              <strong>🗂 Database Result</strong>

              {response?.result?.length > 0 ? (
                <div className="table-wrapper">
                  <table>
                    <thead>
                      <tr>
                        {Object.keys(response.result[0]).map((key) => (
                          <th key={key}>{key}</th>
                        ))}
                      </tr>
                    </thead>

                    <tbody>
                      {response.result.map((row, index) => (
                        <tr key={index}>
                          {Object.values(row).map((value, i) => (
                            <td key={i}>{value}</td>
                          ))}
                        </tr>
                      ))}
                    </tbody>
                  </table>
                </div>
              ) : (
                <p>No data found</p>
              )}
            </div>
          </div>
        )}
      </div>
    </div>
  );
}

export default App;