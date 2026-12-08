
from cache import SemanticCache

# Initialize cache
cache = SemanticCache()

question = "What is Artificial Intelligence?"

answer = "AI enables machines to perform tasks that normally require human intelligence."

print("\n===== DUPLICATE TEST =====")

# First insertion
print("\nFirst attempt:")

result1 = cache.add(question, answer)

print("Insertion successful:", result1)

# Second insertion
print("\nSecond attempt:")

result2 = cache.add(question, answer)

print("Insertion successful:", result2)

# Check total records
print("\nTotal FAISS records:", len(cache.entries))
