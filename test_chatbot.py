"""
Unit tests for the Intelligent Rule-Based Chatbot.
Covers all keyword rules, edge cases, and the ChatLogger utility.
"""

import unittest
import os
import shutil
import datetime
from chatbot import get_response, ChatLogger, _match_rule


class TestGreetings(unittest.TestCase):
    """Test greeting keyword responses."""

    def test_hello(self):
        self.assertEqual(get_response("hello"), "Hello! How can I help you today?")

    def test_hi(self):
        self.assertEqual(get_response("hi"), "Hello! How can I help you today?")

    def test_hello_mixed_case(self):
        self.assertEqual(get_response("Hello there!"), "Hello! How can I help you today?")

    def test_hi_in_sentence(self):
        self.assertEqual(get_response("hi robot"), "Hello! How can I help you today?")


class TestHowAreYou(unittest.TestCase):
    """Test wellbeing keyword responses."""

    def test_lowercase(self):
        self.assertEqual(get_response("how are you"), "I'm doing well. Thanks for asking!")

    def test_mixed_case(self):
        self.assertEqual(get_response("How are you?"), "I'm doing well. Thanks for asking!")

    def test_embedded(self):
        self.assertEqual(get_response("hey how are you doing"), "I'm doing well. Thanks for asking!")


class TestName(unittest.TestCase):
    """Test identity keyword responses."""

    def test_your_name(self):
        self.assertEqual(get_response("what is your name?"), "I am an AI Rule-Based Chatbot.")

    def test_your_name_plain(self):
        self.assertEqual(get_response("your name"), "I am an AI Rule-Based Chatbot.")


class TestHelp(unittest.TestCase):
    """Test help keyword responses."""

    def test_help_standalone(self):
        self.assertEqual(
            get_response("help"),
            "You can ask me basic questions like greetings, my name, or how I am.",
        )

    def test_help_in_sentence(self):
        self.assertEqual(
            get_response("can you help me?"),
            "You can ask me basic questions like greetings, my name, or how I am.",
        )


class TestPython(unittest.TestCase):
    """Test Python keyword responses."""

    def test_python(self):
        self.assertEqual(
            get_response("tell me about python"),
            "Python is a popular programming language used for web development, "
            "data science, artificial intelligence, and automation.",
        )

    def test_python_uppercase(self):
        self.assertEqual(
            get_response("PYTHON"),
            "Python is a popular programming language used for web development, "
            "data science, artificial intelligence, and automation.",
        )


class TestDateTime(unittest.TestCase):
    """Test dynamic date/time responses."""

    def test_time(self):
        response = get_response("what time is it")
        self.assertTrue(response.startswith("The current date and time is"))

    def test_date(self):
        response = get_response("what is the date today")
        self.assertTrue(response.startswith("The current date and time is"))

    def test_day(self):
        response = get_response("what day is it")
        self.assertTrue(response.startswith("The current date and time is"))


class TestThanks(unittest.TestCase):
    """Test thank-you keyword responses."""

    def test_thanks(self):
        self.assertEqual(
            get_response("thanks"),
            "You're welcome! Is there anything else I can help with?",
        )

    def test_thank_you(self):
        self.assertEqual(
            get_response("thank you"),
            "You're welcome! Is there anything else I can help with?",
        )


class TestCreator(unittest.TestCase):
    """Test creator keyword responses."""

    def test_who_made_you(self):
        self.assertEqual(
            get_response("who made you"),
            "I was created as a rule-based chatbot project in Python.",
        )

    def test_creator(self):
        self.assertEqual(
            get_response("who is your creator"),
            "I was created as a rule-based chatbot project in Python.",
        )


class TestJoke(unittest.TestCase):
    """Test joke keyword responses."""

    def test_joke(self):
        self.assertIn("bugs", get_response("tell me a joke"))

    def test_funny(self):
        self.assertIn("bugs", get_response("say something funny"))


class TestWeather(unittest.TestCase):
    """Test weather keyword responses."""

    def test_weather(self):
        self.assertIn("weather.com", get_response("what is the weather like"))


class TestBye(unittest.TestCase):
    """Test goodbye (exact match) responses."""

    def test_bye_exact(self):
        self.assertEqual(get_response("bye"), "Goodbye! Have a great day!")

    def test_bye_not_substring(self):
        # "bye" should only match as an exact word — "bypass" should NOT match
        response = get_response("bypass the filter")
        self.assertNotEqual(response, "Goodbye! Have a great day!")


class TestEmptyInput(unittest.TestCase):
    """Test empty and whitespace-only inputs."""

    def test_empty_string(self):
        self.assertEqual(
            get_response(""),
            "It looks like you didn't say anything. How can I help you?",
        )

    def test_whitespace_only(self):
        self.assertEqual(
            get_response("   "),
            "It looks like you didn't say anything. How can I help you?",
        )

    def test_tabs_and_newlines(self):
        self.assertEqual(
            get_response("\t\n  "),
            "It looks like you didn't say anything. How can I help you?",
        )


class TestFallback(unittest.TestCase):
    """Test fallback response for unrecognized inputs."""

    def test_unknown_question(self):
        response = get_response("what is quantum mechanics?")
        self.assertIn("I'm sorry", response)
        self.assertIn("help", response)


class TestMatchRule(unittest.TestCase):
    """Test the internal _match_rule helper."""

    def test_substring_match(self):
        self.assertTrue(_match_rule("tell me about python", ["python"]))

    def test_exact_match_positive(self):
        self.assertTrue(_match_rule("bye", ["==bye"]))

    def test_exact_match_negative(self):
        self.assertFalse(_match_rule("bypass", ["==bye"]))

    def test_no_match(self):
        self.assertFalse(_match_rule("random text", ["python", "hello"]))


class TestChatLogger(unittest.TestCase):
    """Test the ChatLogger utility."""

    TEST_LOG_DIR = "test_chat_logs"

    def setUp(self):
        """Create a fresh logger for each test."""
        self.logger = ChatLogger(log_dir=self.TEST_LOG_DIR)

    def tearDown(self):
        """Clean up test log directory."""
        if os.path.exists(self.TEST_LOG_DIR):
            shutil.rmtree(self.TEST_LOG_DIR)

    def test_log_file_created(self):
        self.assertTrue(os.path.isfile(self.logger.log_file))

    def test_log_writes_content(self):
        self.logger.log("You", "hello")
        self.logger.log("Chatbot", "Hello! How can I help you today?")
        self.logger.close()

        with open(self.logger.log_file, "r", encoding="utf-8") as f:
            content = f.read()

        self.assertIn("You: hello", content)
        self.assertIn("Chatbot: Hello!", content)
        self.assertIn("Session ended", content)

    def test_log_directory_creation(self):
        custom_dir = os.path.join(self.TEST_LOG_DIR, "nested", "deep")
        logger = ChatLogger(log_dir=custom_dir)
        self.assertTrue(os.path.isdir(custom_dir))
        self.assertTrue(os.path.isfile(logger.log_file))


if __name__ == "__main__":
    unittest.main()
