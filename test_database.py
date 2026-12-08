print("TEST STARTED")

from database import (
    initialize_database,
    save_cache,
    load_all_cache
)

print("Database functions imported")

from embeddings import get_embedding

print("Embedding function imported")


initialize_database()

print("Database initialized successfully!")


question = "What is Artificial Intelligence?"

answer = "AI enables machines to perform tasks that normally require human intelligence."


print("Generating embedding...")

embedding = get_embedding(question)

print("Embedding generated:", len(embedding))


save_cache(question, answer, embedding)

print("Data saved successfully!")


records = load_all_cache()

print("\nStored Cache Records:")

for record in records:
    print("\nQuestion:", record["question"])
    print("Answer:", record["answer"])
    print("Embedding dimensions:", len(record["embedding"]))


print("\nTEST COMPLETED")