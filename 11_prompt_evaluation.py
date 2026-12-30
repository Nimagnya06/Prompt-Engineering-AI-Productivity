# Module 02 - Prompt Evaluation

print("PROMPT EVALUATION EXAMPLE")
print("-------------------------")

weak_prompt = "Tell me about Python."

strong_prompt = """
Explain Python programming to a beginner.
Use simple English and provide three examples.
Keep the explanation short.
"""

print("\nWeak Prompt:")
print(weak_prompt)

print("\nStrong Prompt:")
print(strong_prompt)

print("\nEvaluation:")

criteria = {
    "Clarity": "Strong prompt is clearer.",
    "Specificity": "Strong prompt gives a specific task.",
    "Context": "Strong prompt identifies the beginner level.",
    "Constraints": "Strong prompt specifies length and examples."
}

for criterion, result in criteria.items():
    print(f"{criterion}: {result}")
