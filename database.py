from qdrant_client import QdrantClient
from qdrant_client.models import VectorParams, Distance, PointStruct
import uuid
from embeddings import generate_embedding

# Connect to local Qdrant server
client = QdrantClient(host="127.0.0.1", port=6333)

COLLECTION_NAME = "notes"

def init_db():
    """Initialize the Qdrant collection (idempotent)."""
    collections = [col.name for col in client.get_collections().collections]
    if COLLECTION_NAME not in collections:
        client.create_collection(
            collection_name=COLLECTION_NAME,
            vectors_config=VectorParams(size=384, distance=Distance.COSINE)
        )

def add_note_to_db(patient_id: str, note: str, embedding=None):
    if embedding is None:
        embedding = generate_embedding(note)
    point = PointStruct(
        id=str(uuid.uuid4()),
        vector=embedding,
        payload={"patient_id": patient_id, "note": note}
    )
    client.upsert(collection_name=COLLECTION_NAME, points=[point])

def search_notes_in_db(query_vector, top_k=3):
    search_result = client.search(
        collection_name=COLLECTION_NAME,
        query_vector=query_vector,
        limit=top_k
    )
    results = []
    for hit in search_result:
        results.append({
            "patient_id": hit.payload["patient_id"],
            "note": hit.payload["note"],
            "similarity": float(hit.score)
        })
    return results
