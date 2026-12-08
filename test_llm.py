
from llm import generate_answer

question = "What is Artificial Intelligence? Explain simply."

answer = generate_answer(question)

print("\nQuestion:")
print(question)

print("\nGemini Answer:")
print(answer)
