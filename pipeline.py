
from cache import SemanticCache
from llm import generate_answer


# Initialize semantic cache
cache = SemanticCache()


def get_response(question):

    print("\nUser Question:", question)

    # Step 1: Search existing cache
    result = cache.search(question)

    # Step 2: Check cache HIT
    if result["hit"]:

        print("\nCACHE HIT!")
        print("Similarity:", result["similarity"])

        return result["answer"]

    # Step 3: Cache MISS
    print("\nCACHE MISS!")
    print("Calling Gemini API...")

    # Step 4: Generate answer using Gemini
    answer = generate_answer(question)

    # Step 5: Save answer in cache
    cache.add(question, answer)

    print("Answer saved in cache.")

    return answer
