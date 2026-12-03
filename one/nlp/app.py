import streamlit as st
import joblib

# Load the trained sentiment analysis pipeline
model = joblib.load("sentiment_pipeline.pkl")


# App title
st.title("✈️ Airline Sentiment Analyzer")

# App description
st.write(
    "Enter an airline-related tweet below to predict its sentiment."
)

# Text input area
user_input = st.text_area(
    "Enter your tweet:",
    placeholder="Example: My flight was delayed and the service was terrible..."
)

# Analyze sentiment button
if st.button("Analyze Sentiment"):

    if user_input.strip() == "":
        st.warning("Please enter a tweet first.")

    else:
        # Predict sentiment
        prediction = model.predict([user_input])[0]

        # Convert prediction into sentiment label
        sentiment_labels = {
            0: "Negative",
            1: "Neutral",
            2: "Positive"
        }

        result = sentiment_labels[prediction]

        # Display result
        st.subheader("Predicted Sentiment:")

        if result == "Positive":
            st.success("😊 Positive")

        elif result == "Negative":
            st.error("😞 Negative")

        else:
            st.info("😐 Neutral")