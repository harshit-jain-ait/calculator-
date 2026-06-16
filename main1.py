import streamlit as st
import math

# Page Config
st.set_page_config(
    page_title="Scientific Calculator",
    page_icon="🧮",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
.main {
    background-color: #0E1117;
}

.title {
    text-align: center;
    font-size: 3rem;
    font-weight: bold;
    background: linear-gradient(90deg, #00C9FF, #92FE9D);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin-bottom: 20px;
}

.result-box {
    padding: 20px;
    border-radius: 15px;
    background: linear-gradient(135deg, #1f4037, #99f2c8);
    color: black;
    font-size: 24px;
    font-weight: bold;
    text-align: center;
}

.footer {
    text-align: center;
    color: gray;
    margin-top: 30px;
}
</style>
""", unsafe_allow_html=True)

# Header
st.markdown('<div class="title">🧮 Scientific Calculator</div>',
            unsafe_allow_html=True)

st.write("### Perform Mathematical & Trigonometric Operations")

# Sidebar
st.sidebar.header("⚙️ Calculator Menu")

operation = st.sidebar.selectbox(
    "Select Operation",
    [
        "Addition",
        "Subtraction",
        "Multiplication",
        "Division",
        "Power",
        "Square Root",
        "Sin",
        "Cos",
        "Tan",
        "Log10"
    ]
)

result = None

# Two Number Operations
if operation in ["Addition", "Subtraction", "Multiplication",
                 "Division", "Power"]:

    col1, col2 = st.columns(2)

    with col1:
        num1 = st.number_input("Enter First Number")

    with col2:
        num2 = st.number_input("Enter Second Number")

    if st.button("Calculate 🚀"):

        if operation == "Addition":
            result = num1 + num2

        elif operation == "Subtraction":
            result = num1 - num2

        elif operation == "Multiplication":
            result = num1 * num2

        elif operation == "Division":
            if num2 == 0:
                st.error("Cannot divide by zero!")
            else:
                result = num1 / num2

        elif operation == "Power":
            result = num1 ** num2

# Single Number Operations
else:

    num = st.number_input("Enter Number")

    if st.button("Calculate 🚀"):

        if operation == "Square Root":
            if num < 0:
                st.error("Square root of negative number not possible.")
            else:
                result = math.sqrt(num)

        elif operation == "Sin":
            result = math.sin(math.radians(num))

        elif operation == "Cos":
            result = math.cos(math.radians(num))

        elif operation == "Tan":
            result = math.tan(math.radians(num))

        elif operation == "Log10":
            if num <= 0:
                st.error("Log10 only works for positive numbers.")
            else:
                result = math.log10(num)

# Result Display
if result is not None:
    st.markdown(
        f"""
        <div class="result-box">
            Result = {result}
        </div>
        """,
        unsafe_allow_html=True
    )

# Metrics Section
st.markdown("---")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Operations", "10")

with col2:
    st.metric("Built With", "Python")

with col3:
    st.metric("Framework", "By Harshit Jain.")

st.markdown(
    """
    <div class="footer">
        Developed my Harshit Jain
    </div>
    """,
    unsafe_allow_html=True
)