import chromadb

client = chromadb.Client()

collection = client.get_or_create_collection(name="rag")

def get_db():
    return collection

def clear_db():
    collection.delete(where={})