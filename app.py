
import streamlit as st

# Page configuration
st.set_page_config(
    page_title="BMI Calculator",
    page_icon="⚖️",
    layout="centered"
)

# Custom CSS
st.markdown("""
<style>
    .main {
        background-color: #f5f7fa;
    }
    .title {
        text-align: center;
        color: #2563eb;
        font-size: 40px;
        font-weight: bold;
    }
    .result {
        padding: 20px;
        border-radius: 12px;
        text-align: center;
        background-color: #e0f2fe;
    }
</style>
""", unsafe_allow_html=True)

# App title
st.markdown(
    '<div class="title">⚖️ BMI Calculator</div>',
    unsafe_allow_html=True
)

st.write("### Calculate Your Body Mass Index")
st.write("Enter your details below to calculate your BMI.")

# User input
name = st.text_input("Enter your name")

weight = st.number_input(
    "Weight (kg)",
    min_value=1.0,
    max_value=500.0,
    value=70.0,
    step=0.5
)

height = st.number_input(
    "Height (cm)",
    min_value=50.0,
    max_value=250.0,
    value=170.0,
    step=0.5
)

# Calculate BMI
if st.button("Calculate BMI", use_container_width=True):

    if height > 0 and weight > 0:

        height_m = height / 100
        bmi = weight / (height_m ** 2)

        # BMI category
        if bmi < 18.5:
            category = "Underweight"
            message = "You are below the healthy BMI range."

        elif bmi < 25:
            category = "Normal weight"
            message = "Your BMI is within the healthy range."

        elif bmi < 30:
            category = "Overweight"
            message = "Your BMI is above the healthy range."

        else:
            category = "Obese"
            message = "Your BMI is in the obesity range."

        # Display results
        st.success(f"Hello, {name if name else 'User'}!")

        st.markdown("### Your BMI Result")

        st.metric(
            label="Body Mass Index (BMI)",
            value=f"{bmi:.2f}"
        )

        st.subheader(f"Category: {category}")
        st.info(message)

        # BMI reference
        st.write("### BMI Categories")

        st.write("""
        - Below 18.5: Underweight
        - 18.5 – 24.9: Normal weight
        - 25 – 29.9: Overweight
        - 30 or above: Obese
        """)

        st.caption(
            "Note: BMI is a screening measure, not a diagnosis. "
            "Adult BMI categories may not be appropriate for children "
            "or pregnant individuals."
        )

     
   
    

       
