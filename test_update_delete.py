
from cache import SemanticCache


# Initialize semantic cache
cache = SemanticCache()

# Temporary test record
question = "What is a semantic cache test question?"
original_answer = "This is the original test answer."
updated_answer = "This is the updated test answer."


print("\n========== UPDATE AND DELETE TEST ==========")


# STEP 1: Add a temporary record
print("\n--- STEP 1: ADD CACHE ---")

added = cache.add(question, original_answer)
print("Record added:", added)

# If the test question already exists, update it to a known original answer
if not added:
    print("Test record already exists. Reusing it.")
    cache.update(question, original_answer)


# STEP 2: Update the answer
print("\n--- STEP 2: UPDATE CACHE ---")

updated = cache.update(question, updated_answer)
print("Update successful:", updated)


# STEP 3: Verify updated answer
print("\n--- STEP 3: VERIFY UPDATE ---")

result = cache.search(question)

print("Search result:", result)

if result["hit"] and result["answer"] == updated_answer:
    print("SUCCESS: Updated answer retrieved.")
else:
    print("FAILED: Updated answer not retrieved.")


# STEP 4: Delete the temporary record
print("\n--- STEP 4: DELETE CACHE ---")

deleted = cache.delete(question)
print("Delete successful:", deleted)


# STEP 5: Verify deletion
print("\n--- STEP 5: VERIFY DELETE ---")

print("Remaining FAISS records:", cache.index.ntotal)

if deleted and question not in [entry["question"] for entry in cache.entries]:
    print("SUCCESS: Test record deleted from cache.")
else:
    print("FAILED: Test record may still exist.")


print("\n========== TEST COMPLETED ==========")
