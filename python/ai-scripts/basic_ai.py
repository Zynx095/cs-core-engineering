responses = {
    "hello": "Hi there!",
    "how are you": "I'm functioning properly."
}

while True:

    user = input("You: ").lower()

    if user in responses:
        print("AI:", responses[user])

    elif user == "exit":
        break

    else:
        print("AI: I don't understand.")