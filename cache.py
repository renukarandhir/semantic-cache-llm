
import faiss
import numpy as np

from embeddings import get_embedding
from database import (
    initialize_database,
    save_cache,
    load_all_cache,
    update_cache,
    delete_cache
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

            embedding = np.asarray(
                record["embedding"],
                dtype=np.float32
            ).reshape(1, -1)

            embeddings.append(embedding)

            self.entries.append({
                "question": record["question"],
                "answer": record["answer"]
            })

        embeddings = np.vstack(embeddings)

        # Normalize vectors for cosine similarity
        faiss.normalize_L2(embeddings)

        # Load vectors into FAISS
        self.index.add(embeddings)

        print(f"Loaded {len(self.entries)} cache records.")


    def add(self, question, answer):

        # Step 1: Generate embedding
        embedding = get_embedding(question)

        embedding = np.asarray(
            embedding,
            dtype=np.float32
        ).reshape(1, -1)

        # Step 2: Normalize embedding
        faiss.normalize_L2(embedding)

        # Step 3: Save to SQLite
        saved = save_cache(
            question,
            answer,
            embedding[0]
        )

        # Step 4: Check duplicate
        if not saved:

            print("Cache already exists. Not adding to FAISS.")

            return False

        # Step 5: Add embedding to FAISS
        self.index.add(embedding)

        # Step 6: Store question and answer
        self.entries.append({
            "question": question,
            "answer": answer
        })

        print("Cache record added successfully.")

        return True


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


    # Rebuild FAISS index after deletion
    def rebuild_index(self):

        # Create a fresh FAISS index
        self.index = faiss.IndexFlatIP(384)

        # Clear existing entries
        self.entries = []

        # Load remaining database records
        records = load_all_cache()

        if not records:

            print("No cache records available.")

            return

        embeddings = []

        for record in records:

            embedding = np.asarray(
                record["embedding"],
                dtype=np.float32
            ).reshape(1, -1)

            embeddings.append(embedding)

            self.entries.append({
                "question": record["question"],
                "answer": record["answer"]
            })

        embeddings = np.vstack(embeddings)

        # Normalize embeddings
        faiss.normalize_L2(embeddings)

        # Add remaining records to FAISS
        self.index.add(embeddings)

        print(f"FAISS index rebuilt with {len(self.entries)} records.")


    # Update an existing cache answer
    def update(self, question, new_answer):

        updated = update_cache(
            question,
            new_answer
        )

        if not updated:

            return False

        # Update answer in memory
        for entry in self.entries:

            if entry["question"] == question:

                entry["answer"] = new_answer

                break

        print("Cache updated successfully.")

        return True


    # Delete an existing cache record
    def delete(self, question):

        deleted = delete_cache(question)

        if not deleted:

            return False

        # Rebuild FAISS after deletion
        self.rebuild_index()

        print("Cache deleted successfully.")

        return True
