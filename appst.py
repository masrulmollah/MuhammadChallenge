import streamlit as st
import random

# --- Page Configuration ---
st.set_page_config(
    page_title="Muhammad's Fun Quiz!",
    page_icon="image_8f0047.png",
    layout="centered",
    initial_sidebar_state="expanded"
)

# --- Custom CSS for colorful buttons ---
st.markdown("""
    <style>
        .stButton button {
            background-color: #ff99c8;
            color: white;
            border-radius: 10px;
            border: 2px solid #ff99c8;
            transition: all 0.2s ease-in-out;
            font-weight: bold;
            font-size: 1.2rem;
            width: 100%;
            height: 60px;
            margin: 5px 0;
        }
        .stButton button:hover {
            background-color: #ffb3d9;
            border: 2px solid #ffb3d9;
        }
        .stButton button:active {
            background-color: #ff72b5;
            border: 2px solid #ff72b5;
        }
    </style>
""", unsafe_allow_html=True)


# --- Session State Initialization ---
# Streamlit re-runs the script on every interaction, so we use session_state to
# store variables that should persist across interactions.
if 'score' not in st.session_state:
    st.session_state.score = 0
if 'question_data' not in st.session_state:
    st.session_state.question_data = {}
if 'submitted' not in st.session_state:
    st.session_state.submitted = False
if 'selected_category' not in st.session_state:
    st.session_state.selected_category = 'Random'

# --- Question Generation Function ---
def generate_new_question(category=None):
    """
    Generates a new question based on a selected or random category.
    The question data is stored in st.session_state.
    """
    st.session_state.submitted = False
    
    # Define the types of questions, now including 'odd_man_out'
    question_types = ['addition', 'subtraction', 'multiplication', 'division', 'true_false', 'fill_in_the_blank', 'odd_man_out']

    if category == 'Random':
        question_type = random.choice(question_types)
    elif category == 'True or False':
        question_type = 'true_false'
    elif category == 'Fill in the Blank':
        question_type = 'fill_in_the_blank'
    elif category == 'Odd Man Out':
        question_type = 'odd_man_out'
    else:
        # For 'Addition', 'Subtraction', etc. the string matches the type
        question_type = category.lower()

    if question_type == 'addition':
        num1 = random.randint(1, 10)
        num2 = random.randint(1, 10)
        correct_answer = num1 + num2
        options = [correct_answer]
        # Generate incorrect options
        while len(options) < 4:
            incorrect_answer = correct_answer + random.choice([-2, -1, 1, 2])
            if incorrect_answer > 0 and incorrect_answer not in options:
                options.append(incorrect_answer)
        random.shuffle(options)
        
        st.session_state.question_data = {
            'type': 'addition',
            'text': f"What is {num1} + {num2}?",
            'options': options,
            'correct_answer': correct_answer,
            'user_answer': None
        }

    elif question_type == 'subtraction':
        num1 = random.randint(5, 20)
        num2 = random.randint(1, num1 - 1)
        correct_answer = num1 - num2
        options = [correct_answer]
        # Generate incorrect options
        while len(options) < 4:
            incorrect_answer = correct_answer + random.choice([-2, -1, 1, 2])
            if incorrect_answer >= 0 and incorrect_answer not in options:
                options.append(incorrect_answer)
        random.shuffle(options)
        
        st.session_state.question_data = {
            'type': 'subtraction',
            'text': f"What is {num1} - {num2}?",
            'options': options,
            'correct_answer': correct_answer,
            'user_answer': None
        }
        
    elif question_type == 'multiplication':
        num1 = random.randint(1, 5)
        num2 = random.randint(1, 5)
        correct_answer = num1 * num2
        options = [correct_answer]
        # Generate incorrect options
        while len(options) < 4:
            incorrect_answer = correct_answer + random.choice([-2, -1, 1, 2])
            if incorrect_answer >= 0 and incorrect_answer not in options:
                options.append(incorrect_answer)
        random.shuffle(options)
        
        st.session_state.question_data = {
            'type': 'multiplication',
            'text': f"What is {num1} x {num2}?",
            'options': options,
            'correct_answer': correct_answer,
            'user_answer': None
        }

    elif question_type == 'division':
        # Generate division problems with whole number answers
        result = random.randint(1, 5)
        num2 = random.randint(1, 10)
        num1 = result * num2
        correct_answer = result
        options = [correct_answer]
        # Generate incorrect options
        while len(options) < 4:
            incorrect_answer = correct_answer + random.choice([-2, -1, 1, 2])
            if incorrect_answer > 0 and incorrect_answer not in options:
                options.append(incorrect_answer)
        random.shuffle(options)
        
        st.session_state.question_data = {
            'type': 'division',
            'text': f"What is {num1} ÷ {num2}?",
            'options': options,
            'correct_answer': correct_answer,
            'user_answer': None
        }

    elif question_type == 'odd_man_out':
        # Create a list of numbers where one is the odd one out
        is_odd_one_out_even = random.choice([True, False]) # True: 3 even, 1 odd. False: 3 odd, 1 even.
        options = []
        odd_out_index = random.randint(0, 3)

        for i in range(4):
            num = random.randint(1, 20)
            if i == odd_out_index:
                # This number should be the opposite of the common pattern
                if is_odd_one_out_even: # Expecting odd number
                    if num % 2 == 0: num += 1
                else: # Expecting even number
                    if num % 2 != 0: num += 1
            else:
                # These numbers should follow the common pattern
                if is_odd_one_out_even: # Expecting even numbers
                    if num % 2 != 0: num += 1
                else: # Expecting odd numbers
                    if num % 2 == 0: num += 1
            options.append(num)

        correct_answer = options[odd_out_index]
        
        st.session_state.question_data = {
            'type': 'odd_man_out',
            'text': "Which number is the odd one out?",
            'options': options,
            'correct_answer': correct_answer,
            'user_answer': None
        }

    elif question_type == 'true_false':
        num1 = random.randint(1, 10)
        num2 = random.randint(1, 10)
        is_true = random.choice([True, False])
        
        if is_true:
            correct_answer = num1 + num2
            text = f"Is {num1} + {num2} = {correct_answer}?"
            correct_tf = "True"
        else:
            correct_answer = (num1 + num2) + random.choice([-1, 1])
            text = f"Is {num1} + {num2} = {correct_answer}?"
            correct_tf = "False"
            
        st.session_state.question_data = {
            'type': 'true_false',
            'text': text,
            'correct_answer': correct_tf,
            'user_answer': None
        }

    elif question_type == 'fill_in_the_blank':
        num1 = random.randint(1, 10)
        num2 = random.randint(1, 10)
        operator = random.choice(['+', '-', 'x'])
        
        if operator == '+':
            result = num1 + num2
            text = f"Fill in the blank: {num1} + ___ = {result}"
            correct_answer = num2
        elif operator == '-':
            result = num1 - num2
            text = f"Fill in the blank: {num1} - ___ = {result}"
            correct_answer = num2
        else: # operator == 'x'
            result = num1 * num2
            text = f"Fill in the blank: {num1} x ___ = {result}"
            correct_answer = num2
            
        st.session_state.question_data = {
            'type': 'fill_in_the_blank',
            'text': text,
            'correct_answer': correct_answer,
            'user_answer': None
        }

# --- Answer Checking Function ---
def check_answer(user_answer):
    """
    Checks the user's answer against the correct answer and updates the score.
    """
    st.session_state.submitted = True
    st.session_state.question_data['user_answer'] = user_answer
    correct_answer = st.session_state.question_data['correct_answer']
    
    # Check if the user's answer is correct
    is_correct = False
    if st.session_state.question_data['type'] == 'fill_in_the_blank':
        try:
            if int(user_answer) == correct_answer:
                is_correct = True
        except (ValueError, TypeError):
            # User entered non-integer value or nothing
            is_correct = False
    else:
        if user_answer == correct_answer:
            is_correct = True
            
    if is_correct:
        st.success("Correct!  ")
        st.session_state.score += 10
    else:
        st.error(f"Wrong! The correct answer was: {correct_answer}")
        st.session_state.score -= 10

# --- Sidebar for category selection ---
st.sidebar.title("Select a Category")
new_selected_category = st.sidebar.radio(
    "Choose a question type:",
    ('Random', 'Addition', 'Subtraction', 'Multiplication', 'Division', 'Odd Man Out', 'True or False', 'Fill in the Blank')
)

# Reset score and generate a new question if the category changes
if new_selected_category != st.session_state.selected_category:
    st.session_state.selected_category = new_selected_category
    st.session_state.score = 0
    generate_new_question(st.session_state.selected_category)
    st.rerun() # Rerun the app to display the new question immediately

# --- Main App Logic ---
col1, col2 = st.columns([1, 4])
with col1:
    st.image("muhammad.png", width=100)
with col2:
    st.markdown("<h1><span style='color: #4CAF50;'>I am Mr. Muhammad!</span></h1>", unsafe_allow_html=True)
#st.markdown("I love challenges!")

# Display the current score
st.metric(label="Current Score", value=st.session_state.score, delta=None)

# If no question exists, generate one for the initial load
if not st.session_state.question_data:
    generate_new_question(st.session_state.selected_category)

question = st.session_state.question_data
st.subheader(question['text'])

# Display options based on question type
if question['type'] in ['addition', 'subtraction', 'multiplication', 'division', 'odd_man_out']:
    # Use a form to group buttons and prevent re-rendering on click
    with st.form("quiz_form"):
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            if st.form_submit_button(str(question['options'][0]), disabled=st.session_state.submitted):
                check_answer(question['options'][0])
        with col2:
            if st.form_submit_button(str(question['options'][1]), disabled=st.session_state.submitted):
                check_answer(question['options'][1])
        with col3:
            if st.form_submit_button(str(question['options'][2]), disabled=st.session_state.submitted):
                check_answer(question['options'][2])
        with col4:
            if st.form_submit_button(str(question['options'][3]), disabled=st.session_state.submitted):
                check_answer(question['options'][3])

elif question['type'] == 'true_false':
    with st.form("quiz_form_tf"):
        col1, col2 = st.columns(2)
        with col1:
            if st.form_submit_button("True", disabled=st.session_state.submitted):
                check_answer("True")
        with col2:
            if st.form_submit_button("False", disabled=st.session_state.submitted):
                check_answer("False")
                
elif question['type'] == 'fill_in_the_blank':
    with st.form("quiz_form_fill"):
        user_input = st.text_input("Enter your answer:")
        if st.form_submit_button("Submit", disabled=st.session_state.submitted):
            check_answer(user_input)
            
# Button to get a new question
st.button("Next Question", on_click=generate_new_question, args=(st.session_state.selected_category,))
 