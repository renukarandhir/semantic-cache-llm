#Import libraries
from sentence_transformers import SentenceTransformer #Converts sentences into numerical vectors.
import numpy as np #Helps perform mathematical calculations on vectors.

# Load the pretrained embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")


def get_embedding(text):
    """
    Convert a sentence into a numerical embedding.
    """

    if not text or not text.strip():
        raise ValueError("Text cannot be empty")

#This converts the input question into a 384-dimensional vector.
    embedding = model.encode(
        text,
        normalize_embeddings=True
    )

    return embedding


def calculate_similarity(embedding1, embedding2):
    """
    Calculate cosine similarity between two embeddings.
    """

    similarity = np.dot(embedding1, embedding2) #We calculate cosine similarity using the dot product because our embeddings are normalized.

    return float(similarity)
