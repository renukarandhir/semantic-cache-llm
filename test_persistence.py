
from cache import SemanticCache

print("\n===== PERSISTENCE TEST =====")

# Step 1: Initialize cache
cache = SemanticCache()

# Step 2: Check loaded records
print("\nTotal records loaded:", len(cache.entries))

# Step 3: Search an existing question
query = "How do mitochondria help cells produce energy?"

result = cache.search(query)

# Step 4: Display result
if result["hit"]:

    print("\nCACHE HIT!")
    print("Matched Question:", result["matched_question"])
    print("Similarity:", result["similarity"])
    print("Answer:", result["answer"])

else:

    print("\nCACHE MISS!")
    print("Similarity:", result["similarity"])
