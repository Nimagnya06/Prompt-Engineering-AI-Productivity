# Module 02 - Text Generation

print("TEXT GENERATION PROMPT EXAMPLES")
print("--------------------------------")

prompts = [
    "Write a professional email requesting a job interview.",
    "Create a short Instagram caption about learning AI.",
    "Write a product description for a wireless headphone."
]

for number, prompt in enumerate(prompts, start=1):
    print(f"\nPrompt {number}:")
    print(prompt)
