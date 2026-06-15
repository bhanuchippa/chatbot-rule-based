# Intelligent Rule-Based Chatbot

A console-based, rule-driven chatbot implemented in **Python 3** using only built-in libraries (`datetime`, `os`, `re`, `unittest`). No external packages required.

---

## Features

| Feature | Description |
|---|---|
| **Data-driven rule engine** | Rules are defined as simple `(keywords, response)` tuples — easy to extend without touching logic. |
| **Three matching modes** | Plain substring, word-boundary regex (`\bhi\b`), and exact match (`==bye`). |
| **Dynamic responses** | Date/time queries return the real current date and time. |
| **Conversation logging** | Every session is saved to a timestamped `.txt` file in `chat_logs/`. |
| **Empty input handling** | Blank or whitespace-only inputs receive a friendly prompt. |
| **Case-insensitive** | All input is normalised with `.strip().lower()`. |
| **Graceful exit** | Type `bye` or press `Ctrl+C` to end the session. |

---

## Response Matrix

| User Input Keyword | Chatbot Response |
|---|---|
| `hello` / `hi` | "Hello! How can I help you today?" |
| `how are you` | "I'm doing well. Thanks for asking!" |
| `your name` | "I am an AI Rule-Based Chatbot." |
| `help` | "You can ask me basic questions like greetings, my name, or how I am." |
| `python` | "Python is a popular programming language used for web development, data science, artificial intelligence, and automation." |
| `time` / `date` / `day` | Shows the current date and time dynamically. |
| `thanks` / `thank you` | "You're welcome! Is there anything else I can help with?" |
| `who made you` / `creator` | "I was created as a rule-based chatbot project in Python." |
| `joke` / `funny` | "Why do programmers prefer dark mode? Because light attracts bugs!" |
| `weather` | Directs the user to weather.com for live forecasts. |
| `bye` | "Goodbye! Have a great day!" *(exits the chat loop)* |

---

## Project Structure

```
chatbot rule-based/
├── chatbot.py          # Main chatbot script (rules engine + console loop + logger)
├── demo.py             # Non-interactive demo script showing all responses
├── test_chatbot.py     # Comprehensive unit tests (36 tests)
├── README.md           # This file
└── chat_logs/          # Auto-created directory for session logs
    └── chat_YYYYMMDD_HHMMSS.txt
```

---

## How to Run

### Interactive Mode
Run the chatbot interactively:
```bash
python chatbot.py
```

### Non-Interactive Demo
To see all features, rules, and responses run sequentially without typing, run:
```bash
python demo.py
```

### Sample Session (Interactive)

```
==================================================
      Intelligent Rule-Based Chatbot
==================================================
Chatbot: Hello! I am your AI assistant.
         Type 'bye' to exit.

You: hello
Chatbot: Hello! How can I help you today?

You: tell me a joke
Chatbot: Why do programmers prefer dark mode? Because light attracts bugs!

You: what time is it
Chatbot: The current date and time is Sunday, June 15, 2026 10:55 AM.

You: bye
Chatbot: Goodbye! Have a great day!

[Session saved to chat_logs/chat_20260615_105523.txt]
```

---

## How to Run Tests

```bash
python -m unittest test_chatbot.py -v
```

All **36 tests** cover:
- Every keyword rule (greetings, wellbeing, identity, help, Python, date/time, thanks, creator, jokes, weather, bye)
- Edge cases (empty input, whitespace, tabs/newlines, mixed case, substring vs. whole-word matching)
- Internal helper function (`_match_rule`)
- Conversation logger (`ChatLogger` — file creation, content writing, nested directories)

---

## Adding New Rules

Open `chatbot.py` and add a new tuple to the `RULES` list:

```python
RULES = [
    # ... existing rules ...

    # New rule example
    (["music", "song"],
     "I love music! But I can't play any songs yet. 🎵"),
]
```

No other code changes are needed — the engine picks it up automatically.
