
from cache import SemanticCache

print("\nTEST STARTED")

# Initialize cache
cache = SemanticCache()

# Test 1: Search existing database record
print("\nTEST 1: Existing cache search")

result = cache.search(
    "What is Artificial Intelligence?"
)

print("Result:", result)

# Test 2: Add a new record
print("\nTEST 2: Adding new cache record")

cache.add(
    "What is photosynthesis?",
    "Photosynthesis is the process by which plants use sunlight to make food."
)

# Test 3: Search newly added record
print("\nTEST 3: Searching new record")

result = cache.search(
    "What is photosynthesis?"
)

print("Result:", result)

# Test 4: Restart cache object
print("\nTEST 4: Testing persistence")

new_cache = SemanticCache()

result = new_cache.search(
    "What is photosynthesis?"
)

print("Result after reload:", result)

print("\nTEST COMPLETED")
