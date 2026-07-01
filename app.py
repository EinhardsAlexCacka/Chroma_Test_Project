import chromadb
chroma_client = chromadb.Client()

collection_name = "test_collection"

collection = chroma_client.get_or_create_collection(collection_name)

# Define Text Documents
documents = [
    {"id": "doc1", "text": "Hello, world!"},
    {"id": "doc2", "text": "How are you today?"},
    {"id": "doc3", "text": "Goodbye, see you later!"},
]

# Option A: Loop
#for doc in documents:
#    collection.upsert(ids=[doc["id"]], documents=[doc["text"]])

# Option B: batch
collection.upsert(
    ids=[doc["id"] for doc in documents],
    documents=[doc["text"] for doc in documents],
)

# Define a Query Text
query_text = "Hello, world!"

results = collection.query(
    query_texts=[query_text],
    n_results=3,
)

print(results)
