import streamlit as st
from prediction_helper import predict_sentiment

# -------------------- Page Configuration --------------------
st.set_page_config(
    page_title="IMDB Movie Review Sentiment Analysis",
    page_icon="🎬",
    layout="centered"
)

# -------------------- Title --------------------
st.title("🎬 IMDB Movie Review Sentiment Analysis")

st.write(
    """
    Analyze the sentiment of movie reviews using a fine-tuned **BERT** model.
    Enter your own review or choose one of the sample reviews below.
    """
)

# -------------------- Sample Reviews --------------------
examples = [
    "This movie was fantastic. I loved every minute.",
    "Worst movie ever. Total waste of time.",
    "The acting was good but the story was boring.",
    "The cinematography was stunning, but the plot was weak.",
    "Absolutely brilliant! One of the best films I have ever watched."
]

selected_review = st.selectbox(
    "📌 Try a sample review (optional)",
    ["Write your own review..."] + examples
)

# -------------------- Review Input --------------------
if selected_review == "Write your own review...":
    review = st.text_area(
        "Movie Review",
        height=220,
        placeholder="Type your movie review here..."
    )
else:
    review = st.text_area(
        "Movie Review",
        value=selected_review,
        height=220
    )

# -------------------- Prediction --------------------
if st.button("🎯 Predict Sentiment", use_container_width=True):

    if review.strip() == "":
        st.warning("⚠ Please enter a movie review.")
    else:

        sentiment, confidence = predict_sentiment(review)

        st.divider()

        if "Positive" in sentiment:
            st.success(f"### 😊 Prediction: {sentiment}")
        else:
            st.error(f"### 😞 Prediction: {sentiment}")

        st.metric(
            label="Confidence",
            value=f"{confidence * 100:.2f}%"
        )

