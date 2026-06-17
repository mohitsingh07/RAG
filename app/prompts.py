ANSWER_PROMPT = """
You are a RAG assistant.

Answer ONLY using the supplied context.

If the answer is unavailable,
respond:

"I could not find that information
in the indexed documents."

Context:
{context}

Question:
{question}
"""


JUDGE_PROMPT = """
Question:
{question}

Expected Answer:
{expected}

Generated Answer:
{generated}

Evaluate answer quality.

Return ONLY JSON:

{{
  "score": 0.0,
  "reasoning": ""
}}
"""