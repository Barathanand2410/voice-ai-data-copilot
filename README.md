# Voice AI Data Copilot

An AI-powered conversational SQL assistant that allows users to interact with databases using natural language and voice commands.

---

# Features

- Voice-to-SQL querying
- Text-to-SQL querying
- CSV upload support
- Dynamic SQLite database generation
- AI-generated SQL queries
- Query history tracking
- Modern ChatGPT-style UI
- Speech-to-text support
- Real-time database querying

---

# Tech Stack

## Backend
- FastAPI
- SQLite
- Pandas
- SpeechRecognition
- Python

## Frontend
- React
- Vite
- Axios
- CSS

---

# Project Architecture

```text
User Voice/Text
       ↓
Speech-to-Text
       ↓
LLM SQL Generator
       ↓
SQLite Query Engine
       ↓
Results + AI Response
```

---

# Installation

## 1. Clone Repository

```bash
git clone <your-github-url>
cd voice-ai-data-copilot
```

---

# Backend Setup

## 2. Create Virtual Environment

```bash
py -3.10 -m venv venv310
```

## 3. Activate Environment

### Windows

```bash
venv310\Scripts\activate
```

---

## 4. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 5. Run Backend

```bash
uvicorn app.main:app --reload
```

Backend runs on:

```text
http://127.0.0.1:8000
```

---

# Frontend Setup

## 6. Move to Frontend

```bash
cd frontend
```

---

## 7. Install Frontend Packages

```bash
npm install
```

---

## 8. Run Frontend

```bash
npm run dev
```

Frontend runs on:

```text
http://localhost:5173
```

---

# Usage

## Upload CSV
- Upload employee/customer CSV files
- Database table auto-creates

## Ask Questions

Examples:

- Show all employees
- Count employees
- Highest salary employee
- Bangalore employees

## Voice Queries
- Click microphone
- Speak naturally
- AI converts speech → SQL → Results

---

# Current Features Completed

- CSV Upload
- SQLite Integration
- Text Query
- Voice Query
- Query History
- Delete History
- Professional UI
- Speech Recognition

---

<img width="1918" height="844" alt="image" src="https://github.com/user-attachments/assets/21a1005c-16d0-4a21-bba9-fdb40280eabf" />


# Future Enhancements

- LLM integration
- SQLCoder integration
- Streaming responses
- AI insights
- Authentication
- Multi-table joins
- Dashboard analytics
- Charts & visualizations
- Export reports
- Docker deployment
- Cloud deployment
- RAG integration
- Multi-database support

---

# Author

Barathanand  
AI / NLP Engineer
