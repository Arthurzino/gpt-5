#!/usr/bin/env python3
"""
A simple question-answering system that provides responses to common questions.
"""

import sys
from typing import Dict, Optional


class QuestionAnswerer:
    """A class to handle question-answering functionality."""
    
    def __init__(self):
        self.qa_pairs: Dict[str, str] = {
            "what is your name": "I am a simple question-answering system.",
            "what is python": "Python is a high-level, interpreted programming language known for its simplicity and readability.",
            "what is the capital of france": "The capital of France is Paris.",
            "what is 2+2": "2+2 equals 4.",
            "what is ai": "AI (Artificial Intelligence) is the simulation of human intelligence by machines.",
            "what is machine learning": "Machine Learning is a subset of AI that enables systems to learn from data without being explicitly programmed.",
            "who created python": "Python was created by Guido van Rossum and first released in 1991.",
            "what is the meaning of life": "According to Douglas Adams, it's 42. But philosophically, it's subjective and varies by individual.",
        }
    
    def normalize_question(self, question: str) -> str:
        """Normalize a question by converting to lowercase and removing punctuation."""
        question = question.lower().strip()
        if question.endswith('?'):
            question = question[:-1]
        return question
    
    def answer(self, question: str) -> str:
        """Answer a given question."""
        normalized = self.normalize_question(question)
        
        if normalized in self.qa_pairs:
            return self.qa_pairs[normalized]
        
        for key in self.qa_pairs:
            if key in normalized or normalized in key:
                return self.qa_pairs[key]
        
        return "I don't have an answer to that question. Please try asking something else."
    
    def add_question(self, question: str, answer: str) -> None:
        """Add a new question-answer pair to the system."""
        normalized = self.normalize_question(question)
        self.qa_pairs[normalized] = answer
    
    def list_questions(self) -> list:
        """List all available questions."""
        return sorted(self.qa_pairs.keys())


def main():
    """Main function to run the question-answering system."""
    answerer = QuestionAnswerer()
    
    if len(sys.argv) > 1:
        question = ' '.join(sys.argv[1:])
        answer = answerer.answer(question)
        print(f"Q: {question}")
        print(f"A: {answer}")
    else:
        print("Question-Answering System")
        print("=" * 50)
        print("\nAvailable questions:")
        for i, q in enumerate(answerer.list_questions(), 1):
            print(f"{i}. {q}?")
        print("\nUsage: python answer_questions.py <your question>")
        print("Example: python answer_questions.py What is Python?")


if __name__ == "__main__":
    main()
