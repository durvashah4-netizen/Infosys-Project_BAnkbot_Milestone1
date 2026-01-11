import streamlit as st

# -------------------------------
# Sidebar Navigation
# -------------------------------
st.sidebar.title("Streamlit Tutorial")
option = st.sidebar.selectbox(
    "Choose Step",
    [
        "Step 1: Basic App",
        "Step 2: Text Input",
        "Step 3: Button",
        "Step 4: Calculator",
        "Step 5: Operations",
        "Step 6: Checkbox",
        "Step 7: Slider",
        "Step 8: File Upload",
        "Step 9: Columns Layout"
    ]
)

# -------------------------------
# Step 1: Basic App
# -------------------------------
if option == "Step 1: Basic App":
    st.title("My First Streamlit App")
    st.write("Hi Students 👋")

# -------------------------------
# Step 2: Text Input
# -------------------------------
elif option == "Step 2: Text Input":
    st.title("Text Input Example")
    name = st.text_input("Enter your name:", key="name_step2")
    st.write("You typed:", name)

# -------------------------------
# Step 3: Button
# -------------------------------
elif option == "Step 3: Button":
    st.title("Button Example")
    name = st.text_input("Enter your name:", key="name_step3")

    if st.button("Greet"):
        st.write("Hello", name)

# -------------------------------
# Step 4: Calculator
# -------------------------------
elif option == "Step 4: Calculator":
    st.title("Simple Calculator")

    a = st.number_input("First number:", value=0, key="a_step4")
    b = st.number_input("Second number:", value=0, key="b_step4")

    if st.button("Calculate Sum"):
        st.write("Sum:", a + b)

# -------------------------------
# Step 5: Operations
# -------------------------------
elif option == "Step 5: Operations":
    st.title("Operations Calculator")

    a = st.number_input("First number:", value=0, key="a_step5")
    b = st.number_input("Second number:", value=0, key="b_step5")

    operation = st.selectbox(
        "Choose operation:",
        ["Add", "Subtract", "Multiply"]
    )

    if st.button("Calculate"):
        if operation == "Add":
            result = a + b
        elif operation == "Subtract":
            result = a - b
        else:
            result = a * b

        st.write("Result:", result)

# -------------------------------
# Step 6: Checkbox
# -------------------------------
elif option == "Step 6: Checkbox":
    st.title("Checkbox Example")
    show = st.checkbox("Show message")

    if show:
        st.write("Hello Students!")

# -------------------------------
# Step 7: Slider
# -------------------------------
elif option == "Step 7: Slider":
    st.title("Slider Example")
    age = st.slider("Select your age:", 1, 100)
    st.write("Your age is:", age)

# -------------------------------
# Step 8: File Upload
# -------------------------------
elif option == "Step 8: File Upload":
    st.title("File Upload Example")

    file = st.file_uploader("Upload a text file", type=["txt"])

    if file is not None:
        content = file.read().decode("utf-8")
        st.write(content)

# -------------------------------
# Step 9: Columns Layout
# -------------------------------
elif option == "Step 9: Columns Layout":
    st.title("Column Layout Example")

    col1, col2 = st.columns(2)

    with col1:
        st.write("This is left column")

    with col2:
        st.write("This is right column")
