# Dictionary for predefined responses
responses = {
    "hi": "Hello! How can I help you today?",
    "how are you": "I'm just a bot, but I'm doing great! How about you?",
    "bye": "Goodbye! Have a nice day!",
}

# Variable to store the user's name
user_name = None

print("ChatBot: Hello! I'm your friendly chatbot.")
print("ChatBot: You can ask me questions, do math, or just chat. Type 'bye' to exit.")

while True:
    user_input = input("You: ").strip().lower()

    # Exit condition
    if user_input == "bye":
        print("ChatBot:", responses["bye"])
        break

    # Check if name is saved
    if user_name is None:
        if "my name is" in user_input:
            user_name = user_input.replace("my name is", "").strip().title()
            print(f"ChatBot: Nice to meet you, {user_name}!")
            continue

    # Math operations
    if "+" in user_input:
        parts = user_input.split("+")
        try:
            num1 = int(parts[0].strip())
            num2 = int(parts[1].strip())
            print(f"ChatBot: The sum is {num1 + num2}")
        except ValueError:
            print("ChatBot: Please enter numbers correctly.")
        continue

    if "-" in user_input:
        parts = user_input.split("-")
        try:
            num1 = int(parts[0].strip())
            num2 = int(parts[1].strip())
            print(f"ChatBot: The difference is {num1 - num2}")
        except ValueError:
            print("ChatBot: Please enter numbers correctly.")
        continue

    # Known questions
    if user_input in responses:
        print("ChatBot:", responses[user_input])
    else:
        # Handles unknown input
        if user_name:
            print(f"ChatBot: Sorry {user_name}, I don't know the answer to that.")
        else:
            print("ChatBot: Sorry, I don't know the answer to that.")
