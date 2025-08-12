print("🤖 ChatBot: Hello! I’m your friendly chatbot. Type 'bye' anytime to exit.")

while True:
    user_input = input("You: ").lower()

    if user_input in ["hi", "hello", "hey"]:
        print("🤖 ChatBot: Hello there! How’s your day going?")
    elif "how are you" in user_input:
        print("🤖 ChatBot: I’m doing great, thanks! And you?")
    elif "your name" in user_input:
        print("🤖 ChatBot: I’m ChatBot, your virtual assistant.")
    elif "help" in user_input:
        print("🤖 ChatBot: I can answer greetings, tell my name, or just have a friendly chat.")
    elif "good morning" in user_input:
        print("🤖 ChatBot: Good morning! Hope you have a wonderful day ahead.")
    elif "good night" in user_input:
        print("🤖 ChatBot: Good night! Sleep well and take care.")
    elif "bye" in user_input:
        print("🤖 ChatBot: Goodbye! It was nice talking to you.")
        break
    else:
        print("🤖 ChatBot: Hmm... I’m not sure I understand, but I’m learning every day!")
