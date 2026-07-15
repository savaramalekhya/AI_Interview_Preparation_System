import streamlit as st

from modules.rag_pipeline import retrieve_content
from modules.rag_pipeline import generate_questions

from modules.prompts import QUESTION_PROMPT

from modules.evaluator import evaluate_answer


st.title("AI Interview Preparation System using RAG")


menu = st.sidebar.selectbox(
    "Select Option",
    [
        "Generate Questions",
        "Evaluate Answer"
    ]
)


if menu == "Generate Questions":

    st.header("Interview Question Generator")

    topic = st.text_input(
        "Enter Topic"
    )

    if st.button("Generate"):

        context = retrieve_content(topic)

        final_prompt = QUESTION_PROMPT.format(
            context=context
        )

        questions = generate_questions(final_prompt)

        st.write(questions)


elif menu == "Evaluate Answer":

    st.header("Answer Evaluation")

    question = st.text_input(
        "Enter Question"
    )

    answer = st.text_area(
        "Enter Your Answer"
    )

    if st.button("Evaluate"):

        result = evaluate_answer(
            question,
            answer
        )

        st.write(result)
        