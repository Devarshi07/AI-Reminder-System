# 🔔 AI Reminder System

An intelligent reminder system powered by OpenAI GPT-4 that understands natural language.

## Features

- 🤖 Natural language processing with GPT-4
- 📅 Smart date and time extraction
- 🔔 Create multiple reminders at once
- 💾 PostgreSQL database storage

## Prerequisites

- Python 3.10+
- OpenAI API Key
- PostgreSQL

## Installation

1. **Clone the repository**
```bash
git clone <your-repo-url>
cd your-project
```

2. **Create virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Setup PostgreSQL Database**
```bash
# Create database
createdb reminder_db

# Or using psql
psql -U postgres
CREATE DATABASE reminder_db;
\q
```

5. **Create `.env` file**
```bash
# .env
OPENAI_API_KEY=sk-your-openai-key-here
DATABASE_URL=postgresql://postgres:password@localhost:5432/reminder_db
```

## Running the Application

### Start FastAPI Backend
```bash
uvicorn app.main:app --reload
```
Backend will run on: http://localhost:8000

### Start Streamlit Frontend (New Terminal)
```bash
streamlit run streamlit_app.py
```
Frontend will run on: http://localhost:8501

## Usage

Simply type your reminder in natural language:

- "Call Mom tomorrow at 10 AM"
- "Buy groceries today at 5 PM and gym at 7 PM"
- "Meeting next Monday at 2 PM"
- "Doctor appointment on 15-12-2025 at 3:30 PM"

## Tech Stack

- **Backend:** FastAPI
- **Frontend:** Streamlit
- **AI:** OpenAI GPT-4
- **Database:** PostgreSQL

## Project Structure
```
project/
├── app/
│   ├── __init__.py
│   ├── main.py          # FastAPI app
│   ├── routes.py        # API endpoints
│   ├── services.py      # AI processing
│   ├── models.py        # Database models
│   └── database.py      # Database setup
├── streamlit_app.py     # Streamlit UI
├── requirements.txt     # Dependencies
├── .env                 # Environment variables (create this)
└── README.md
```

## API Endpoints

- `POST /reminders/` - Create reminder(s)
- `GET /reminders/` - Get all reminders
