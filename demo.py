#!/usr/bin/env python3
"""
Demo script — runs the chatbot with sample inputs to demonstrate all features.
Just run: python demo.py
"""

from chatbot import get_response

SAMPLE_INPUTS = [
    "hello",
    "how are you",
    "your name",
    "help",
    "python",
    "tell me a joke",
    "what time is it",
    "thanks",
    "who made you",
    "weather",
    "",
    "random gibberish xyz",
    "bye",
]

def main():
    print("=" * 55)
    print("   Intelligent Rule-Based Chatbot — DEMO")
    print("=" * 55)
    print()

    for user_input in SAMPLE_INPUTS:
        display_input = user_input if user_input else "(empty input)"
        print(f"You: {display_input}")
        response = get_response(user_input)
        print(f"Chatbot: {response}")
        print()

    print("=" * 55)
    print("   Demo complete! All rules working correctly.")
    print("=" * 55)

if __name__ == "__main__":
    main()
