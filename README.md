# HealthSearch API

A FastAPI-based Healthcare Notes Vector Database application that allows adding and searching patient notes using semantic embeddings. Designed for quick retrieval of relevant notes for healthcare professionals.

---

## Project Overview

HealthSearch API provides endpoints to:

- Add patient notes (`/add_note`)
- Search notes by semantic similarity (`/search_note` and `/search_notes`)  

The project uses a vector database (Qdrant) for storing embeddings of notes and enables fast semantic search.

---

## Setup Instructions

### Environment Prerequisites

- Python 3.11+
- Git (for repository clone)
- Qdrant vector database (local or Docker)
- Windows/Linux/Mac OS

### Dependency Installation

1. Clone the repository:

```bash
git clone <your-repo-url>
cd <project-folder>
Create and activate a virtual environment:

bash
Copy code
python -m venv venv
# Windows
venv\Scripts\activate
# Linux/Mac
source venv/bin/activate
Install dependencies:

bash
Copy code
pip install -r requirements.txt
Qdrant Setup
Download and run Qdrant: Qdrant Download

Default port: 6333

Ensure localhost:6333 is accessible

Configuration
API Key: "checkmed123" (used in request headers)

Ports:

FastAPI: 8000

Qdrant: 6333

Run the API
bash
Copy code
uvicorn main:app --reload
Open browser at http://127.0.0.1:8000/docs for Swagger UI

Testing the Endpoints
POST /add_note
powershell
Copy code
$headers = @{
    "x-api-key" = "checkmed123"
    "Content-Type" = "application/json"
}

$body = @{
    patient_id = "123"
    note       = "Patient has mild fever and cough"
} | ConvertTo-Json

Invoke-RestMethod -Uri "http://127.0.0.1:8000/add_note" -Method POST -Headers $headers -Body $body
Expected Response:

json
Copy code
{
    "message": "Note added successfully"
}
POST /search_note
powershell
Copy code
$body = @{
    patient_id = "123"
    note       = "mild fever"
} | ConvertTo-Json

Invoke-RestMethod -Uri "http://127.0.0.1:8000/search_note" -Method POST -Headers $headers -Body $body
Expected Response:

json
Copy code
{
    "results": [
        {
            "id": "123_23",
            "score": 0.98,
            "patient_id": "123",
            "note": "Patient has mild fever and cough"
        }
    ]
}
GET /search_notes
powershell
Copy code
$headers = @{ "x-api-key" = "checkmed123" }
Invoke-RestMethod -Uri "http://127.0.0.1:8000/search_notes?query=mild fever" -Method GET -Headers $headers
Expected Response:

json
Copy code
[
    {
        "id": "123_23",
        "score": 0.98,
        "patient_id": "123",
        "note": "Patient has mild fever and cough"
    }
]
Design Decisions
Tech Stack: FastAPI, Python, Qdrant vector database

Architecture: REST API with semantic search via embeddings

Libraries:

qdrant-client for vector DB integration

pydantic for request validation

Trade-offs: Qdrant is chosen over SQL for fast similarity search

Embeddings: Currently dummy embeddings; can be upgraded to OpenAI or other models

Database Design
Collection: notes

Vector size: 384

Payload: {patient_id, note}

Distance metric: Cosine similarity

Each note ID: {patient_id}_{length_of_note}

Unit Testing
Located in tests/ folder

Uses pytest for testing critical functionalities:

Note ingestion (add_note_to_db)

Search accuracy (search_notes_in_db)

Tests cover edge cases and error conditions (invalid API key, missing fields)

Project Metadata
Estimated time spent: 8-10 hours

Bonus features: API key authentication, unit tests, GET endpoint

Known limitations:

Dummy embeddings

No real user authentication

Limited database error handling

Future improvements:

Integrate real embedding models

Full CRUD operations

Enhanced logging and monitoring

Contact
Author: Pooja Barola

Email: pujabarola78537@gmail.com
GitHub: https://github.com/poojabarola2004