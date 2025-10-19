from fastapi import FastAPI, HTTPException, Header
from pydantic import BaseModel
from database import init_db, add_note_to_db, search_notes_in_db
from embeddings import generate_embedding

app = FastAPI(title="Healthcare Notes Vector DB")

API_KEY = "checkmed123"

class Note(BaseModel):
    patient_id: str
    note: str

@app.on_event("startup")
def startup_event():
    init_db()

def verify_api_key(x_api_key: str):
    if x_api_key != API_KEY:
        raise HTTPException(status_code=401, detail="Unauthorized")

@app.post("/add_note")
def add_note(note: Note, x_api_key: str = Header(...)):
    verify_api_key(x_api_key)
    embedding = generate_embedding(note.note)
    add_note_to_db(note.patient_id, note.note, embedding)
    return {"status": "success", "patient_id": note.patient_id}

@app.post("/search_note")
def search_note(note: Note, top_k: int = 3, x_api_key: str = Header(...)):
    verify_api_key(x_api_key)
    embedding = generate_embedding(note.note)
    results = search_notes_in_db(embedding, top_k)
    return {"results": results}
