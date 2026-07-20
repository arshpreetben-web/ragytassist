from db import get_db

def make_human_answer(text, query):
    text = text.replace("\n", " ").strip()

    # basic clean
    sentences = [s.strip() for s in text.split(".") if len(s.split()) > 5]
    core = ". ".join(sentences[:2])

    # simple explanation layer
    explanation = f"This video explains that {core.lower()}."

    # real-life interpretation 
    example = " In real life, this means people often judge situations based on limited information, which can lead to incorrect conclusions."

    return (explanation + example)[:350] + "..."


def query_rag(query):
    db = get_db()

    results = db.query(query_texts=[query], n_results=3)

    docs = results["documents"][0]
    metas = results["metadatas"][0]

    best_text = docs[0]
    best_meta = metas[0]

    final_answer = make_human_answer(best_text, query)

    sources = []
    for d, m in zip(docs, metas):
        sources.append({
            "chunk": d,
            "video_id": m["video_id"],
            "timestamp": f"{round(m['start'],2)}s - {round(m['end'],2)}s"
        })

    return {
        "final_answer": final_answer,
        "best_timestamp": f"{round(best_meta['start'],2)}s - {round(best_meta['end'],2)}s",
        "sources": sources
    }