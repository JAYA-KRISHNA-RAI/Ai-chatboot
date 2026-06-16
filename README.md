# Local AI Chatbot with Ollama

A simple terminal-based AI chatbot built with Python and Ollama. This project runs completely on your local machine without requiring any paid API keys.

## Features

* Chat with a local AI model
* Runs in the terminal
* No internet required after model download
* No API costs
* Beginner-friendly Python project

## Requirements

* Python 3.10+
* Ollama installed
* A downloaded Ollama model (e.g., `qwen2.5:0.5b`)

## Installation

### 1. Install Ollama

Download and install Ollama from the official website.

### 2. Download a Model

```bash
ollama run qwen2.5:0.5b
```

This downloads the model to your computer.

### 3. Install Python Dependencies

```bash
pip install ollama
```

## Usage

Run the chatbot:

```bash
python chatbot.py
```

Example:

```text
Local AI Chat
Type 'bye' to exit

You: Hello
Bot: Hello! How can I help you today?

You: What is Python?
Bot: Python is a high-level programming language...

You: bye
```

## Project Structure

```text
.
├── chatbot.py
└── README.md
```

## Source Code

```python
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
```

## Future Improvements

* Conversation memory
* Save chat history
* Multiple AI models
* Voice input/output
* Personal assistant commands
* GUI using Tkinter or Streamlit

## License

This project is open source and available under the MIT License.
