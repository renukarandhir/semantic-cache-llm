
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


# =====================================
# SAVE CACHE
# =====================================

def save_cache(question, answer, embedding):

    connection = get_connection()
    cursor = connection.cursor()

    # Check whether question already exists
    cursor.execute("""
        SELECT id FROM cache
        WHERE question = ?
    """, (question,))

    existing_record = cursor.fetchone()

    # Prevent duplicate insertion
    if existing_record:

        connection.close()

        print("Duplicate question found. Skipping insertion.")

        return False

    # Convert NumPy embedding into JSON
    embedding_json = json.dumps(
        np.asarray(embedding).tolist()
    )

    # Insert new record
    cursor.execute("""
        INSERT INTO cache (question, answer, embedding)
        VALUES (?, ?, ?)
    """, (question, answer, embedding_json))

    connection.commit()
    connection.close()

    print("Cache record saved successfully.")

    return True


# =====================================
# LOAD ALL CACHE RECORDS
# =====================================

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


# =====================================
# UPDATE CACHE
# =====================================

def update_cache(question, new_answer):

    connection = get_connection()
    cursor = connection.cursor()

    # Check whether question exists
    cursor.execute("""
        SELECT id FROM cache
        WHERE question = ?
    """, (question,))

    existing_record = cursor.fetchone()

    if not existing_record:

        connection.close()

        print("Question not found. Cannot update.")

        return False

    # Update existing answer
    cursor.execute("""
        UPDATE cache
        SET answer = ?
        WHERE question = ?
    """, (new_answer, question))

    connection.commit()
    connection.close()

    print("Cache answer updated successfully.")

    return True


# =====================================
# DELETE CACHE
# =====================================

def delete_cache(question):

    connection = get_connection()
    cursor = connection.cursor()

    # Delete matching question
    cursor.execute("""
        DELETE FROM cache
        WHERE question = ?
    """, (question,))

    deleted = cursor.rowcount > 0

    connection.commit()
    connection.close()

    if deleted:

        print("Cache record deleted successfully.")

    else:

        print("Question not found. Nothing to delete.")

    return deleted
