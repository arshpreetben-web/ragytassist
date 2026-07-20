from fastapi import FastAPI
from ingest import ingest
from rag_pipeline import query_rag
from db import clear_db
from evaluation import run_evaluation

app = FastAPI()

@app.post("/ingest")
def ingest_video(video_id: str):
    ingest(video_id)
    return {"message": "Video processed successfully"}


@app.get("/query")
def ask_question(q: str):
    return query_rag(q)



@app.get("/evaluate")
def evaluate_system():
    return run_evaluation()