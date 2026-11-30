import streamlit as st
import streamlit.components.v1 as components
from workflow import run_workflow

st.set_page_config(
    page_title="SmartTour AI",
    page_icon="✈️",
    layout="wide"
)

st.title("✈️ SmartTour AI")
st.subheader("Your Personal AI Travel Planner")
st.write("Plan your next trip with the power of AI!")

with st.form("trip_form"):

    destination = st.text_input("Destination")

    col1, col2 = st.columns(2)

    with col1:
        days = st.number_input(
            "Duration (Days)", min_value=1, value=3
        )

    with col2:
        budget = st.number_input(
            "Budget (EGP)", min_value=0, value=5000
        )

    interests = st.text_area("Your Interests")
    email = st.text_input("Your Email")

    submitted = st.form_submit_button(
        "Generate My Travel Plan ✈️",
        use_container_width=True
    )

if submitted:

    form_data = {
        "Destination": destination,
        "Duration (Days)": days,
        "Budget (EGP)": budget,
        "Interests": interests,
        "User Email": email
    }

    if not destination.strip():
        st.error("Please enter a destination.")

    elif "@" not in email:
        st.error("Please enter a valid email.")

    else:
        try:
            with st.spinner("Generating your travel plan..."):
                result = run_workflow(form_data)

            st.success("Your itinerary is ready!")

            st.subheader("Your Travel Plan")

            components.html(
                result["html"],
                height=900,
                scrolling=True
            )

            st.success(
                f"Saved to Google Sheets and sent to {result['email']}"
            )

        except Exception as e:
            st.error(f"Error: {e}")