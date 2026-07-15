from modules.rag_pipeline import llm
from modules.prompts import EVALUATION_PROMPT


def evaluate_answer(question, answer):

    final_prompt = EVALUATION_PROMPT.format(
        question=question,
        answer=answer
    )

    response = llm.invoke(final_prompt)

    return response.content