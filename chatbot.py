#!/usr/bin/env python3
"""
Intelligent Rule-Based Chatbot
A simple rule-based console chatbot built using only Python's built-in libraries.
Features:
  - Data-driven rule engine (easy to add new rules)
  - Conversation history logging to a text file
  - Graceful handling of empty inputs
  - Case-insensitive keyword matching
"""

import datetime
import os
import re
import sys

# Ensure UTF-8 output on Windows terminals
if sys.stdout.encoding != "utf-8":
    sys.stdout.reconfigure(encoding="utf-8")

# ─────────────────────────────────────────────
# Rule Definitions
# ─────────────────────────────────────────────
# Each rule is a tuple: (list_of_keywords, response_string)
# Rules are checked in order; the first match wins.
# Keywords prefixed with "==" require an exact match.
# Keywords prefixed with "\\b" use word-boundary matching (regex).

RULES = [
    # Greetings (\\b prefix ensures "hi" matches as a whole word, not inside "something")
    (["hello", "\\bhi\\b"],
     "Hello! How can I help you today?"),

    # Wellbeing
    (["how are you"],
     "I'm doing well. Thanks for asking!"),

    # Identity
    (["your name"],
     "I am an AI Rule-Based Chatbot."),

    # Help
    (["help"],
     "You can ask me basic questions like greetings, my name, or how I am."),

    # Python
    (["python"],
     "Python is a popular programming language used for web development, "
     "data science, artificial intelligence, and automation."),

    # Date & time
    (["time", "date", "day"],
     None),  # Special: handled dynamically in get_response()

    # Thanks
    (["thanks", "thank you"],
     "You're welcome! Is there anything else I can help with?"),

    # Creator / who made you
    (["who made you", "who created you", "creator"],
     "I was created as a rule-based chatbot project in Python."),

    # Jokes
    (["joke", "funny"],
     "Why do programmers prefer dark mode? Because light attracts bugs!"),

    # Weather (informational)
    (["weather"],
     "I'm a simple chatbot and can't check live weather, but you can visit weather.com for forecasts!"),

    # Goodbye (exact match)
    (["==bye"],
     "Goodbye! Have a great day!"),
]


def _match_rule(cleaned_input: str, keywords: list) -> bool:
    """
    Check if the cleaned user input matches any keyword in the list.

    Keyword prefixes:
      - '==' : exact match required
      - contains '\\b' : word-boundary regex match (uses re.search)
      - otherwise : plain substring match
    """
    for kw in keywords:
        if kw.startswith("=="):
            # Exact match
            if cleaned_input == kw[2:]:
                return True
        elif "\\b" in kw:
            # Word-boundary regex match
            if re.search(kw, cleaned_input):
                return True
        else:
            # Plain substring match
            if kw in cleaned_input:
                return True
    return False


def get_response(user_input: str) -> str:
    """
    Process the user input and return the appropriate rule-based response.

    Args:
        user_input (str): The raw string input from the user.

    Returns:
        str: The chatbot's response.
    """
    # 1. Clean input: Convert to lowercase and strip whitespace
    cleaned_input = user_input.strip().lower()

    # 2. Handle empty inputs gracefully
    if not cleaned_input:
        return "It looks like you didn't say anything. How can I help you?"

    # 3. Walk through rules in order; first match wins
    for keywords, response in RULES:
        if _match_rule(cleaned_input, keywords):
            # Dynamic response for date/time
            if response is None:
                now = datetime.datetime.now()
                return (
                    f"The current date and time is "
                    f"{now.strftime('%A, %B %d, %Y %I:%M %p')}."
                )
            return response

    # 4. Default fallback response
    return (
        "I'm sorry, I didn't quite understand that. "
        "Could you please rephrase or type 'help' for a list of things you can ask?"
    )


# ─────────────────────────────────────────────
# Conversation History Logger
# ─────────────────────────────────────────────
class ChatLogger:
    """Logs the conversation to a timestamped text file."""

    def __init__(self, log_dir: str = "chat_logs"):
        self.log_dir = log_dir
        os.makedirs(self.log_dir, exist_ok=True)
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        self.log_file = os.path.join(self.log_dir, f"chat_{timestamp}.txt")
        self._write_header()

    def _write_header(self):
        with open(self.log_file, "w", encoding="utf-8") as f:
            f.write("=" * 50 + "\n")
            f.write("  Intelligent Rule-Based Chatbot — Session Log\n")
            f.write(f"  Started: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write("=" * 50 + "\n\n")

    def log(self, speaker: str, message: str):
        """Append a single exchange line to the log file."""
        with open(self.log_file, "a", encoding="utf-8") as f:
            timestamp = datetime.datetime.now().strftime("%H:%M:%S")
            f.write(f"[{timestamp}] {speaker}: {message}\n")

    def close(self):
        """Write a footer to close out the log."""
        with open(self.log_file, "a", encoding="utf-8") as f:
            f.write(f"\n{'=' * 50}\n")
            f.write(f"  Session ended: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"{'=' * 50}\n")


# ─────────────────────────────────────────────
# Main Chat Loop
# ─────────────────────────────────────────────
def main():
    """
    Main loop to run the console chatbot interaction.
    Logs every exchange to a file in the chat_logs/ directory.
    """
    logger = ChatLogger()

    print("=" * 50)
    print("      Intelligent Rule-Based Chatbot")
    print("=" * 50)
    print("Chatbot: Hello! I am your AI assistant.")
    print("         Type 'bye' to exit.\n")
    logger.log("Chatbot", "Hello! I am your AI assistant. Type 'bye' to exit.")

    while True:
        try:
            user_input = input("You: ")
            logger.log("You", user_input)

            response = get_response(user_input)
            print(f"Chatbot: {response}\n")
            logger.log("Chatbot", response)

            if user_input.strip().lower() == "bye":
                break

        except (KeyboardInterrupt, EOFError):
            farewell = "Goodbye! Have a great day!"
            print(f"\nChatbot: {farewell}")
            logger.log("Chatbot", farewell)
            break

    logger.close()
    print(f"[Session saved to {logger.log_file}]")


if __name__ == "__main__":
    main()
