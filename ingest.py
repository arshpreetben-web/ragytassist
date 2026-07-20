from youtube_transcript_api import YouTubeTranscriptApi
from sentence_transformers import SentenceTransformer, util
from db import get_db

model = SentenceTransformer('all-MiniLM-L6-v2')


def get_transcript(video_id):
    api = YouTubeTranscriptApi()
    transcript_list = api.fetch(video_id)

    return [
        {
            "text": t.text,
            "start": t.start,
            "end": t.start + t.duration
        }
        for t in transcript_list
    ]


def topic_aware_split(transcript, threshold=0.6):
    segments = []
    current = []

    for i in range(len(transcript) - 1):
        current.append(transcript[i])

        emb1 = model.encode(transcript[i]["text"])
        emb2 = model.encode(transcript[i + 1]["text"])

        sim = util.cos_sim(emb1, emb2).item()

        if sim < threshold:
            segments.append(current)
            current = []

    if current:
        segments.append(current)

    return segments


def ingest(video_id):
    db = get_db()

    transcript = get_transcript(video_id)

    segments = topic_aware_split(transcript)

    for i, seg in enumerate(segments):
        text = " ".join([s["text"] for s in seg])

        db.add(
            documents=[text],
            metadatas=[{
                "video_id": video_id,
                "start": seg[0]["start"],
                "end": seg[-1]["end"]
            }],
            ids=[f"{video_id}_{i}"]
        )
def fixed_chunk_split(transcript, size=5):
    segments = []

    for i in range(0, len(transcript), size):
        segments.append(transcript[i:i+size])

    return segments