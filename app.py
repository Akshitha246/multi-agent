import streamlit as st
from agents.tutor_agent import TutorAgent
from agents.quiz_agent import QuizAgent

tutor = TutorAgent()
quiz = QuizAgent()

st.title("AI Tutor")

subject = st.text_input("Enter topic")

difficulty = st.slider("Difficulty", 1, 3)

if st.button("Teach Me"):

    explanation = tutor.teach(subject, difficulty)

    st.write(explanation)

if st.button("Generate Quiz"):

    questions = quiz.create_quiz(subject)

    st.write(questions)