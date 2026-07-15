QUESTION_PROMPT = """
You are an AI Interview Preparation Assistant.

Based on the following context, generate important interview questions.

Context:
{context}

Generate clear interview questions.
"""

EVALUATION_PROMPT = """
You are an AI Interview Evaluator.

Question:
{question}

Answer:
{answer}

Evaluate the answer and give:
1. Score out of 10
2. Strengths
3. Improvements
"""