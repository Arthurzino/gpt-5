#!/usr/bin/env python3
"""
Unit tests for the question-answering system.
"""

import unittest
from answer_questions import QuestionAnswerer


class TestQuestionAnswerer(unittest.TestCase):
    """Test cases for the QuestionAnswerer class."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.answerer = QuestionAnswerer()
    
    def test_normalize_question(self):
        """Test question normalization."""
        self.assertEqual(
            self.answerer.normalize_question("What is Python?"),
            "what is python"
        )
        self.assertEqual(
            self.answerer.normalize_question("  WHAT IS AI?  "),
            "what is ai"
        )
    
    def test_answer_exact_match(self):
        """Test answering with exact question match."""
        answer = self.answerer.answer("What is Python?")
        self.assertIn("Python", answer)
        self.assertIn("programming language", answer)
    
    def test_answer_partial_match(self):
        """Test answering with partial question match."""
        answer = self.answerer.answer("Tell me what is Python")
        self.assertIn("Python", answer)
    
    def test_answer_unknown_question(self):
        """Test answering unknown questions."""
        answer = self.answerer.answer("What is the weather today?")
        self.assertIn("don't have an answer", answer)
    
    def test_add_question(self):
        """Test adding a new question-answer pair."""
        self.answerer.add_question("What is testing?", "Testing is important.")
        answer = self.answerer.answer("What is testing?")
        self.assertEqual(answer, "Testing is important.")
    
    def test_list_questions(self):
        """Test listing all available questions."""
        questions = self.answerer.list_questions()
        self.assertIsInstance(questions, list)
        self.assertGreater(len(questions), 0)
        self.assertIn("what is python", questions)
    
    def test_case_insensitive(self):
        """Test that questions are case-insensitive."""
        answer1 = self.answerer.answer("what is python")
        answer2 = self.answerer.answer("WHAT IS PYTHON")
        answer3 = self.answerer.answer("What Is Python")
        self.assertEqual(answer1, answer2)
        self.assertEqual(answer2, answer3)


if __name__ == "__main__":
    unittest.main()
