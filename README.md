# AI Summarizer API

A REST API that summarizes text using OpenAI's GPT-3.5 and stores results in PostgreSQL.

## Tech Stack

- Python
- FastAPI
- PostgreSQL
- SQLAlchemy
- OpenAI API

## Endpoints

- `POST /summarize` — Submit text and get a summary
- `GET /summaries` — Get all summaries
- `GET /summaries/{id}` — Get a summary by ID

## Setup

1. Clone the repo
2. Create a virtual environment and install dependencies:

```bash
pip install -r requirements.txt
```

3. Create a `.env` file:
