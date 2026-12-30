# Module 02 - Text Classification

print("TEXT CLASSIFICATION EXAMPLE")
print("---------------------------")

reviews = [
    "I love this product!",
    "This product is terrible.",
    "The product arrived today."
]

categories = [
    "Positive",
    "Negative",
    "Neutral"
]

for review, category in zip(reviews, categories):
    print("\nReview:", review)
    print("Category:", category)
