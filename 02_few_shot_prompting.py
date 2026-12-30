```python
# Module 02 - Few-Shot Prompting

print("FEW-SHOT PROMPTING EXAMPLE")
print("--------------------------")

# Examples provided to guide AI
examples = [
    ("Excellent product!", "Positive"),
    ("Very bad quality.", "Negative"),
    ("I love this phone!", "Positive")
]

print("\nExamples:")

for review, sentiment in examples:
    print(f"Review: {review} -> {sentiment}")

# New input
new_review = "Wonderful service!"

print("\nNew Review:")
print(new_review)

print("\nTask: Classify the new review as Positive or Negative.")
```
