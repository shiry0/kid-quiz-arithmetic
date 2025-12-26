import streamlit as st

# Page configuration
st.set_page_config(page_title="Arithmetic Quiz for Kids", page_icon="➕", layout="centered")

# Initialize session state
if 'score' not in st.session_state:
    st.session_state.score = 0
if 'question_index' not in st.session_state:
    st.session_state.question_index = 0
if 'quiz_complete' not in st.session_state:
    st.session_state.quiz_complete = False
if 'answered' not in st.session_state:
    st.session_state.answered = False

# Quiz questions
questions = [
    {
        "question": "What does the + operator do in Python?",
        "options": ["Subtraction", "Addition", "Multiplication", "Division"],
        "correct": 1,
        "explanation": "The + operator adds numbers together! Example: 5 + 3 = 8"
    },
    {
        "question": "What is 10 + 5 in Python?",
        "options": ["5", "10", "15", "50"],
        "correct": 2,
        "explanation": "10 + 5 equals 15!"
    },
    {
        "question": "What operator do you use for subtraction?",
        "options": ["+", "-", "*", "/"],
        "correct": 1,
        "explanation": "The - operator subtracts! Example: 10 - 3 = 7"
    },
    {
        "question": "What is 20 - 8?",
        "options": ["12", "28", "8", "10"],
        "correct": 0,
        "explanation": "20 - 8 equals 12!"
    },
    {
        "question": "Which operator is used for multiplication?",
        "options": ["x", "*", "+", "×"],
        "correct": 1,
        "explanation": "In Python, we use * for multiplication! Example: 4 * 3 = 12"
    },
    {
        "question": "What is 6 * 4?",
        "options": ["10", "24", "64", "12"],
        "correct": 1,
        "explanation": "6 * 4 equals 24!"
    },
    {
        "question": "Which operator divides numbers?",
        "options": ["/", "\\", "-", "%"],
        "correct": 0,
        "explanation": "The / operator divides numbers! Example: 10 / 2 = 5.0"
    },
    {
        "question": "What is 15 / 3?",
        "options": ["3", "5", "5.0", "12"],
        "correct": 2,
        "explanation": "15 / 3 equals 5.0 (division always gives a decimal in Python!)"
    },
    {
        "question": "What does the ** operator do?",
        "options": ["Multiplication", "Division", "Power/Exponent", "Addition"],
        "correct": 2,
        "explanation": "** means 'to the power of'! Example: 2 ** 3 = 8 (2 × 2 × 2)"
    },
    {
        "question": "What is 3 ** 2?",
        "options": ["6", "5", "9", "8"],
        "correct": 2,
        "explanation": "3 ** 2 means 3 × 3 = 9!"
    },
    {
        "question": "What does the % operator do?",
        "options": ["Percentage", "Modulus (remainder)", "Division", "Multiplication"],
        "correct": 1,
        "explanation": "% gives you the remainder! Example: 10 % 3 = 1 (10 ÷ 3 = 3 remainder 1)"
    },
    {
        "question": "What is 17 % 5?",
        "options": ["2", "3", "5", "12"],
        "correct": 0,
        "explanation": "17 % 5 = 2 (17 ÷ 5 = 3 remainder 2)"
    },
    {
        "question": "What does // do in Python?",
        "options": ["Comments", "Floor division (no decimals)", "Regular division", "Multiplication"],
        "correct": 1,
        "explanation": "// divides and removes the decimal part! Example: 17 // 5 = 3"
    },
    {
        "question": "What is 20 // 6?",
        "options": ["3", "3.33", "4", "14"],
        "correct": 0,
        "explanation": "20 // 6 = 3 (removes the decimal, just gives the whole number part)"
    },
    {
        "question": "In 5 + 3 * 2, what's calculated first?",
        "options": ["5 + 3", "3 * 2", "Both at once", "From right to left"],
        "correct": 1,
        "explanation": "Multiplication comes before addition! So 3 * 2 = 6, then 5 + 6 = 11"
    }
]

# Title and header
st.title("➕ Python Arithmetic Quiz for Kids!")
st.markdown("### Learn Math Operators in Python")

# Progress bar
if not st.session_state.quiz_complete:
    progress = st.session_state.question_index / len(questions)
    st.progress(progress)
    st.write(f"Question {st.session_state.question_index + 1} of {len(questions)}")

# Quiz logic
if not st.session_state.quiz_complete:
    current_q = questions[st.session_state.question_index]

    st.markdown(f"## {current_q['question']}")
    st.write("")

    # Display options
    selected = st.radio(
        "Choose your answer:",
        current_q['options'],
        key=f"q_{st.session_state.question_index}"
    )

    st.write("")

    if not st.session_state.answered:
        # Show Submit button
        col1, col2, col3 = st.columns([1, 1, 1])
        with col2:
            if st.button("Submit Answer", type="primary", use_container_width=True):
                selected_index = current_q['options'].index(selected)

                if selected_index == current_q['correct']:
                    st.session_state.feedback = "correct"
                    st.session_state.score += 1
                else:
                    st.session_state.feedback = "incorrect"

                st.session_state.answered = True
                st.rerun()

    # Show feedback and next button after submission
    if st.session_state.answered:
        if st.session_state.feedback == "correct":
            st.success("🎉 Correct! Well done!")
        else:
            st.error(f"❌ Oops! The correct answer is: {current_q['options'][current_q['correct']]}")

        st.info(f"💡 {current_q['explanation']}")

        st.write("")
        col1, col2, col3 = st.columns([1, 1, 1])
        with col2:
            if st.session_state.question_index < len(questions) - 1:
                if st.button("Next Question ➡️", type="primary", use_container_width=True):
                    st.session_state.question_index += 1
                    st.session_state.answered = False
                    st.rerun()
            else:
                if st.button("See Results 🎯", type="primary", use_container_width=True):
                    st.session_state.quiz_complete = True
                    st.rerun()

else:
    # Quiz complete - show results
    st.balloons()
    st.markdown("## 🎊 Quiz Complete!")

    score_percentage = (st.session_state.score / len(questions)) * 100

    st.metric("Your Score", f"{st.session_state.score}/{len(questions)}", f"{score_percentage:.0f}%")

    if score_percentage == 100:
        st.success("🌟 Perfect Score! You're a math wizard!")
    elif score_percentage >= 75:
        st.success("🎉 Great job! You know your operators well!")
    elif score_percentage >= 50:
        st.info("👍 Good effort! Keep practicing!")
    else:
        st.warning("💪 Keep learning! Math gets easier with practice!")

    st.write("")
    if st.button("🔄 Try Again", type="primary", use_container_width=True):
        st.session_state.score = 0
        st.session_state.question_index = 0
        st.session_state.quiz_complete = False
        st.session_state.answered = False
        st.rerun()

# Sidebar with tips
with st.sidebar:
    st.markdown("### 📚 Operator Guide")
    st.markdown("""
    **Basic Operators:**

    ➕ **Addition (+)**
    - `5 + 3` = 8
    - Adds numbers together

    ➖ **Subtraction (-)**
    - `10 - 4` = 6
    - Takes away numbers

    ✖️ **Multiplication (*)**
    - `6 * 3` = 18
    - Multiplies numbers

    ➗ **Division (/)**
    - `15 / 3` = 5.0
    - Divides (always gives decimal)

    ---

    **Special Operators:**

    🔋 **Power (**)**
    - `2 ** 3` = 8
    - (2 × 2 × 2)

    📦 **Floor Division (//)**
    - `17 // 5` = 3
    - Divides, removes decimal

    🔢 **Modulus (%)**
    - `17 % 5` = 2
    - Gets the remainder
    """)

    st.markdown("---")
    st.markdown("### 🎯 Current Score")
    st.write(f"✨ {st.session_state.score} correct answers")

    st.markdown("---")
    st.markdown("### 💡 Order Matters!")
    st.write("Remember: ** → * / // % → + -")
    st.write("Use parentheses () to change order!")