from ollama import chat

print("Local AI Chat")
print("Type 'bye' to exit\n")

while True:
    user = input("You: ")

    if user.lower() == "bye":
        break

    response = chat(
        model="qwen2.5:0.5b",
        messages=[
            {"role": "user", "content": user}
        ]
    )

    print("Bot:", response.message.content)
    print()