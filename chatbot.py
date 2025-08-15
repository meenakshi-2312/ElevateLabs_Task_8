print("Simple Chatbot (type 'bye' to exit)")

while True:
    user_input = input("You: ").lower()  # Take input & convert to lowercase for matching

    if user_input == "hello":
        print("Bot: Hi there! How are you?")
    elif user_input == "how are you":
        print("Bot: I’m doing great! Thanks for asking.")
    elif user_input == "what is your name":
        print("Bot: I’m your friendly Python chatbot.")
    elif user_input == "bye":
        print("Bot: Goodbye! Have a nice day.")
        break
    else:
        print("Bot: I’m not sure how to respond to that.")
