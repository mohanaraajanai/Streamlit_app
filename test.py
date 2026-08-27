import streamlit as st

st.title("My First Streamlit App")
st.write("Welcome to my Streamlit app!")
st.header("This is a header")
st.subheader("This is a subheader")

name = st.text_input("Enter your name:", key="name_input")
if st.button("Submit"):
    name = st.session_state.name_input
    st.write(f"Hello, {name}!")

number = st.slider("Select a number:", 0, 100, key="number_slider")
if st.button("Show Number"):
    number = st.session_state.number_slider
    st.write(f"You selected: {number}")     

city = st.selectbox("Select your city:", ["New York", "Los Angeles", "Chicago", "Houston", "Phoenix"], key="city_select")
if st.button("Show City"):
    city = st.session_state.city_select
    st.write(f"You selected: {city}")   

agree = st.checkbox("I agree to the terms and conditions", key="agree_checkbox")
if agree:
    st.write("Thank you for agreeing to the terms and conditions.")

st.info("This is an informational message.")
st.success("This is a success message.")
st.warning("This is a warning message.")
st.error("This is an error message.")