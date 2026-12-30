# Module 02 - AI Productivity Toolkit

print("================================")
print("       AI PRODUCTIVITY TOOLKIT")
print("================================")

def show_prompts():
    print("\n1. Email Writing")
    print("Write a professional email about [your topic].")

    print("\n2. Content Creation")
    print("Create an engaging social media post about [topic].")

    print("\n3. Summarization")
    print("Summarize the following text into 5 key points: [text].")

    print("\n4. Coding Assistance")
    print("Explain this Python code and suggest improvements: [code].")

    print("\n5. Learning Assistance")
    print("Teach me [topic] using simple explanations and examples.")

while True:
    print("\nChoose an option:")
    print("1. View all productivity prompts")
    print("2. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        show_prompts()

    elif choice == "2":
        print("Thank you for using the AI Productivity Toolkit!")
        break

    else:
        print("Invalid choice. Please try again.")
