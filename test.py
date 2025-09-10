import streamlit as st

# Initialize session state for the slider value
if 'slider_value' not in st.session_state:
    st.session_state.slider_value = 5  # Default value


# Display current value
st.write(f"Current value: {st.session_state.slider_value}")

# Create columns for the buttons to display them side by side
col1, col2, col3 = st.columns([1, 1, 2])

with col1:
    # Decrease button
    if st.button("Decrease -1"):
        st.session_state.slider_value -= 1

with col2:
    # Increase button
    if st.button("Increase +1"):
        st.session_state.slider_value += 1

# Slider that reflects the session state value
slider_value = st.slider(
    "Adjust the value:",
    min_value=0,
    max_value=10,
    value=st.session_state.slider_value,
    key="slider_widget"
)

# Update session state when slider is moved manually
if slider_value != st.session_state.slider_value:
    st.session_state.slider_value = slider_value

# Optional: Add some constraints to prevent going beyond min/max
if st.session_state.slider_value < 0:
    st.session_state.slider_value = 0
if st.session_state.slider_value > 10:
    st.session_state.slider_value = 10

# Display the updated value
st.write(f"Updated value: {st.session_state.slider_value}")