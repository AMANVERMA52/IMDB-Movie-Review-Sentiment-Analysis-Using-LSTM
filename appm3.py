import streamlit as st
import tensorflow as tf
import joblib
import numpy as np

# Load the pre-trained model and tokenizer
model = tf.keras.models.load_model('movie_review_model.h5')
tokenizer = joblib.load('tokenizer.pkl')

# Function to preprocess the input text
def preprocess_text(text):
    # Convert to lowercase
    text = text.lower()
    
    # Tokenize the text using the tokenizer
    sequences = tokenizer.texts_to_sequences([text])
    
    # Pad the sequence to ensure uniform length (300 words)
    padded_sequence = tf.keras.preprocessing.sequence.pad_sequences(sequences, maxlen=300)
    
    return padded_sequence

# Streamlit UI setup
st.title("Movie Review Sentiment Analysis")

# Create a small text input box for review input
user_input = st.text_area("Enter your movie review below:", height=100)

# Add a button to trigger prediction
if st.button("Predict"):
    if user_input:
        # Preprocess the input text
        processed_text = preprocess_text(user_input)
        
        # Predict the sentiment probability
        prediction_prob = model.predict(processed_text)
        
        # Calculate the probabilities for positive and negative classes
        pos_prob = prediction_prob[0][0]  # Probability for positive class
        neg_prob = 1 - pos_prob  # Probability for negative class
        
        # Display the probabilities in percentages
        st.write(f"**Positive Sentiment Probability**: {pos_prob * 100:.2f}%")
        st.write(f"**Negative Sentiment Probability**: {neg_prob * 100:.2f}%")
        
        # Classify based on the probability threshold
        if pos_prob > 0.5:
            st.write("### Prediction: **Positive**")
        else:
            st.write("### Prediction: **Negative**")
    else:
        st.write("Please enter a review to predict its sentiment.")
