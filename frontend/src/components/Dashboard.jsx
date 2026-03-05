import React, { useState } from "react";
import axios from "axios";
import { useNavigate } from "react-router-dom";
import "./dashboard.css";

function Dashboard() {
  const navigate = useNavigate();

  const [file, setFile] = useState(null);
  const [summary, setSummary] = useState("");
  const [documentId, setDocumentId] = useState(null);

  const [question, setQuestion] = useState("");
  const [messages, setMessages] = useState([]);

  const handleFileChange = (e) => {
    setFile(e.target.files[0]);
  };

  const handleLogout = () => {
    // remove stored auth data
    localStorage.removeItem("token");
    localStorage.removeItem("user");

    // redirect to login page
    navigate("/login");
  };

  // Upload PDF
  const uploadPDF = async () => {

    if (!file) {
      alert("Please upload a PDF first");
      return;
    }

    const formData = new FormData();
    formData.append("file", file);

    try {

      const res = await axios.post(
        "http://127.0.0.1:8000/upload",
        formData
      );

      setDocumentId(res.data.document_id);

      alert("PDF uploaded successfully!");

    } catch (error) {
      console.error(error);
      alert("Upload failed");
    }
  };

  // Generate summary
  const generateSummary = async () => {

    if (!documentId) {
      alert("Upload a document first");
      return;
    }

    try {

      const res = await axios.get(
        `http://127.0.0.1:8000/summarize/${documentId}`
      );

      setSummary(res.data.summary);

    } catch (error) {
      console.error(error);
      alert("Failed to generate summary");
    }
  };

  // Ask question
  const askQuestion = async () => {

    if (!question) return;

    const userMessage = {
      type: "user",
      text: question
    };

    setMessages((prev) => [...prev, userMessage]);

    try {

      const res = await axios.post(
        "http://127.0.0.1:8000/ask",
        { question }
      );

      const botMessage = {
        type: "bot",
        text: res.data.answer,
        confidence: res.data.confidence,
        sources: res.data.sources
      };

      setMessages((prev) => [...prev, botMessage]);

    } catch (error) {
      console.error(error);
    }

    setQuestion("");
  };

  return (
    <div className="dashboard-container">

      {/* Navbar */}
      <nav className="dashboard-navbar">
        <h2>AI-Powered PDF Assistant</h2>
        <button className="logout-btn" onClick={handleLogout}>Logout</button>
      </nav>

      <div className="dashboard-main">

        {/* LEFT PANEL */}
        <div className="upload-panel">

          <h1>Upload Your PDF</h1>

          <input
            type="file"
            accept=".pdf"
            onChange={handleFileChange}
          />

          {file && (
            <p className="file-name">
              Uploaded File: {file.name}
            </p>
          )}

          <button
            className="summary-btn"
            onClick={uploadPDF}
          >
            Upload PDF
          </button>

          <button
            className="summary-btn"
            onClick={generateSummary}
          >
            Generate Summary
          </button>

          {summary && (
            <div className="summary-box">
              <h2>AI Generated Summary</h2>
              <p>{summary}</p>
            </div>
          )}

        </div>

        {/* RIGHT PANEL CHAT */}
        <div className="chat-panel">

          <h2>Ask Questions</h2>

          <div className="chat-messages">

            {messages.map((msg, index) => (

              <div
                key={index}
                className={
                  msg.type === "user"
                    ? "chat-user"
                    : "chat-bot"
                }
              >

                <p>{msg.text}</p>

                {msg.type === "bot" && (
                  <div className="chat-meta">

                    <p>
                      Confidence: {msg.confidence}
                    </p>

                    {msg.sources?.map((s, i) => (
                      <p key={i}>
                        Source → Document {s.document} | Page {s.page}
                      </p>
                    ))}

                  </div>
                )}

              </div>

            ))}

          </div>

          <div className="chat-input">

            <input
              value={question}
              onChange={(e) => setQuestion(e.target.value)}
              placeholder="Ask about your document..."
            />

            <button onClick={askQuestion} className="send-btn">
              Send
            </button>

          </div>

        </div>

      </div>

      <footer className="footer">
        <p>
          © {new Date().getFullYear()} AI-Powered PDF Assistant
        </p>
      </footer>

    </div>
  );
}

export default Dashboard;