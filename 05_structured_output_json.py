# Module 02 - Structured Output (JSON)

import json

print("STRUCTURED OUTPUT EXAMPLE")
print("-------------------------")

student = {
    "name": "Rahul",
    "course": "Prompt Engineering",
    "level": "Beginner",
    "completed": True
}

# Convert Python dictionary into JSON format
json_output = json.dumps(student, indent=4)

print("\nJSON Output:")
print(json_output)

# Convert JSON back into Python data
python_data = json.loads(json_output)

print("\nStudent Name:", python_data["name"])
print("Course:", python_data["course"])
