
import sqlite3
import json
import numpy as np
from pathlib import Path

# Database location
DB_PATH = Path("data/semantic_cache.db")


def get_connection():
    # Create data folder if it doesn't exist
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)

    return sqlite3.connect(DB_PATH)


def initialize_database():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS cache (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            question TEXT NOT NULL,
            answer TEXT NOT NULL,
            embedding TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.commit()
    connection.close()


def save_cache(question, answer, embedding):

    connection = get_connection()
    cursor = connection.cursor()

    # Convert NumPy embedding into JSON
    embedding_json = json.dumps(
        np.asarray(embedding).tolist()
    )

    cursor.execute("""
        INSERT INTO cache (question, answer, embedding)
        VALUES (?, ?, ?)
    """, (question, answer, embedding_json))

    connection.commit()
    connection.close()


def load_all_cache():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT question, answer, embedding
        FROM cache
        ORDER BY id
    """)

    rows = cursor.fetchall()
    connection.close()

    results = []

    for question, answer, embedding_json in rows:

        embedding = np.array(
            json.loads(embedding_json),
            dtype=np.float32
        )

        results.append({
            "question": question,
            "answer": answer,
            "embedding": embedding
        })

    return results
