import pytest
from database import init_db, add_note_to_db, search_notes_in_db
from embeddings import generate_embedding
import numpy as np

dummy_embedding = np.random.rand(384).tolist()

def test_init_db():
    init_db()  # Should not fail even if collection exists

def test_add_and_search_note():
    patient_id = "test123"
    note = "Patient has mild fever"
    add_note_to_db(patient_id, note, dummy_embedding)
    results = search_notes_in_db(dummy_embedding, top_k=1)
    assert len(results) > 0
    assert results[0]["patient_id"] == patient_id
    assert results[0]["note"] == note

def test_search_empty_embedding():
    empty_embedding = [0.0]*384
    results = search_notes_in_db(empty_embedding, top_k=1)
    assert isinstance(results, list)
