
from embeddings import get_embedding, calculate_similarity

# Three sample questions
question1 = "What is Artificial Intelligence?"

question2 = "Explain AI in simple words."

question3 = "What is the capital of India?"


# Generate embeddings
embedding1 = get_embedding(question1)
embedding2 = get_embedding(question2)
embedding3 = get_embedding(question3)


# Calculate similarity
similarity1 = calculate_similarity(
    embedding1, embedding2
)

similarity2 = calculate_similarity(
    embedding1, embedding3
)


# Display results
print("Question 1:", question1)
print("Question 2:", question2)
print("Question 3:", question3)

print("\nEmbedding dimensions:", len(embedding1))

print("\nSimilarity between Q1 and Q2:", round(similarity1, 4))

print("Similarity between Q1 and Q3:", round(similarity2, 4))
