from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy.orm import Session
from dotenv import load_dotenv
from database import get_db, create_tables, Summary
from pydantic import BaseModel
import openai
import uuid
import os

load_dotenv()

app = FastAPI()

openai.api_key = os.getenv('OPENAI_API_KEY')

@app.on_event('startup')
def startup():
    create_tables()

class SummarizeRequest(BaseModel):
    text: str

@app.get('/')
def read_root():
    return {'status': 'AI Summarizer API is running'}

@app.post('/summarize')
def summarize(request: SummarizeRequest, db: Session = Depends(get_db)):
    if not request.text:
        raise HTTPException(status_code=400, detail='Text is required.')
    
    response = openai.chat.completions.create(
        model='gpt-3.5-turbo',
        messages=[
            {'role': 'system', 'content': 'You are a helpful assistant that summarizes text concisely.'},
            {'role': 'user', 'content': f'Summarize this text: {request.text}'}
        ]
    )
    
    summary_text = response.choices[0].message.content
    
    summary = Summary(
        id=str(uuid.uuid4()),
        original_text=request.text,
        summary=summary_text
    )
    db.add(summary)
    db.commit()
    
    return {'summary': summary_text}

@app.get('/summaries')
def get_summaries(db: Session = Depends(get_db)):
    summaries = db.query(Summary).all()
    return summaries

@app.get('/summaries/{summary_id}')
def get_summary(summary_id: str, db: Session = Depends(get_db)):
    summary = db.query(Summary).filter(Summary.id == summary_id).first()
    if not summary:
        raise HTTPException(status_code=404, detail='Summary not found.')
    return summary