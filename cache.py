
import faiss
import numpy as np

from embeddings import get_embedding
from database import (
    initialize_database,
    save_cache,
    load_all_cache
)


class SemanticCache:

    def __init__(self, similarity_threshold=0.70):

        self.similarity_threshold = similarity_threshold

        # Create FAISS index
        self.index = faiss.IndexFlatIP(384)

        # Store questions and answers
        self.entries = []

        # Initialize SQLite database
        initialize_database()

        # Load previously saved records
        self.load_existing_cache()

    def load_existing_cache(self):

        records = load_all_cache()

        if not records:
            print("No previous cache records found.")
            return

        embeddings = []

        for record in records:

            embedding = record["embedding"]

            embedding = np.asarray(
                embedding,
                dtype=np.float32
            ).reshape(1, -1)

            embeddings.append(embedding)

            self.entries.append({
                "question": record["question"],
                "answer": record["answer"]
            })

        # Combine all embeddings
        embeddings = np.vstack(embeddings)

        # Normalize vectors for cosine similarity
        faiss.normalize_L2(embeddings)

        # Load vectors into FAISS
        self.index.add(embeddings)

        print(f"Loaded {len(self.entries)} cache records.")

    def add(self, question, answer):

        # Generate embedding
        embedding = get_embedding(question)

        embedding = np.asarray(
            embedding,
            dtype=np.float32
        ).reshape(1, -1)

        # Normalize embedding
        faiss.normalize_L2(embedding)

        # Save to SQLite
        save_cache(
            question,
            answer,
            embedding[0]
        )

        # Add to FAISS
        self.index.add(embedding)

        # Store question and answer in memory
        self.entries.append({
            "question": question,
            "answer": answer
        })

        print("Cache record added successfully.")

    def search(self, query):

        if len(self.entries) == 0:

            return {
                "hit": False,
                "answer": None,
                "similarity": 0.0
            }

        # Generate query embedding
        query_embedding = get_embedding(query)

        query_embedding = np.asarray(
            query_embedding,
            dtype=np.float32
        ).reshape(1, -1)

        # Normalize query vector
        faiss.normalize_L2(query_embedding)

        # Search FAISS
        scores, indices = self.index.search(
            query_embedding,
            1
        )

        similarity = float(scores[0][0])
        position = int(indices[0][0])

        # Check similarity threshold
        if similarity >= self.similarity_threshold:

            return {
                "hit": True,
                "answer": self.entries[position]["answer"],
                "similarity": similarity,
                "matched_question": self.entries[position]["question"]
            }

        return {
            "hit": False,
            "answer": None,
            "similarity": similarity
        }
