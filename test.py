import streamlit as st

# Initialize the counter in session state if it doesn't exist
if 'count' not in st.session_state:
    st.session_state.count = 0

st.title("Streamlit Button Counter")

# Create a button to increment the counter
if st.button("Increment Count"):
    st.session_state.count += 1

# Display the current count
st.write(f"Current Count: {st.session_state.count}")