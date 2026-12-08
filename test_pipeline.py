from pipeline import get_response

print("\n========== SEMANTIC CACHE TEST ==========")

question = "How do mitochondria help cells produce energy?"

answer = get_response(question)

print("\nAnswer:", answer)

print("\n========== TEST COMPLETED ==========")