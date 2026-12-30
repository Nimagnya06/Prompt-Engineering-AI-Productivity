# Module 02 - Context, Instructions and Constraints

print("PROMPT STRUCTURE EXAMPLE")
print("------------------------")

context = "I am a beginner learning Python."

instruction = "Explain what a Python variable is."

constraints = [
    "Use simple English.",
    "Give only two examples.",
    "Keep the explanation short."
]

print("\nContext:")
print(context)

print("\nInstruction:")
print(instruction)

print("\nConstraints:")

for rule in constraints:
    print("- " + rule)

print("\nComplete Prompt:")
print(context)
print(instruction)
print(" ".join(constraints))
