# IMDB Movie Review Sentiment Analysis Using LSTM

## Overview

This project is an **AI-based Movie Review Sentiment Analysis System** built using **Natural Language Processing (NLP)** and **Deep Learning**.

The system uses an **LSTM (Long Short-Term Memory) Recurrent Neural Network** trained on the **IMDB Movie Review Dataset** to classify movie reviews into:

- Positive Sentiment
- Negative Sentiment

The project contains two main parts:

1. **Model Training**
   - Data preprocessing
   - Tokenization
   - LSTM model training
   - Model evaluation
   - Saving model and tokenizer

2. **Web Application**
   - Streamlit-based user interface
   - Real-time movie review prediction
   - Positive and negative probability display

---

# Features

- Text sentiment classification using LSTM
- Natural Language Processing pipeline
- Text preprocessing
- Stopword removal
- Lemmatization
- Tokenization
- Sequence padding
- Deep learning prediction
- Interactive Streamlit web application
- Probability-based sentiment output

---

# Dataset

The project uses the **IMDB Movie Review Dataset**.

Dataset file:

```
IMDB Dataset.csv
```

Dataset contains:

- 50,000 movie reviews
- 25,000 positive reviews
- 25,000 negative reviews

Dataset format:

| Column | Description |
|--------|-------------|
| review | Movie review text |
| sentiment | Review label |

Sentiment mapping:

| Sentiment | Label |
|-----------|-------|
| Positive | 1 |
| Negative | 0 |

Example:

| Review | Sentiment |
|--------|-----------|
| This movie was amazing and enjoyable | Positive |
| This movie was terrible and boring | Negative |

---

# Technologies Used

- Python
- TensorFlow
- Keras
- Streamlit
- Pandas
- NumPy
- NLTK
- Scikit-learn
- Joblib

---

# Project Structure

```
IMDB-Sentiment-Analysis/

│
├── IMDB Dataset.csv
│
├── train.py
│
├── app.py
│
├── movie_review_model.h5
│
├── tokenizer.pkl
│
├── requirements.txt
│
└── README.md

```

---

# Installation

## Clone Repository

```bash
git clone <repository-url>
```

Go to project folder:

```bash
cd IMDB-Sentiment-Analysis
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Requirements

Create:

```
requirements.txt
```

Add:

```
tensorflow
streamlit
pandas
numpy
scikit-learn
nltk
joblib
```

---

# Model Training

The training script performs:

1. Load IMDB dataset
2. Convert sentiment labels into numerical values
3. Clean review text
4. Remove punctuation
5. Remove stopwords
6. Apply lemmatization
7. Tokenize reviews
8. Convert text into sequences
9. Apply padding
10. Train LSTM model
11. Evaluate model
12. Save trained model and tokenizer

Run training:

```bash
python train.py
```

---

# Text Preprocessing

Input reviews are processed using:

- Lowercase conversion
- Punctuation removal
- Tokenization
- Stopword removal
- Lemmatization
- Sequence conversion
- Padding

Example:

Before:

```
The movie was really amazing and enjoyable!
```

After:

```
movie really amazing enjoyable
```

---

# LSTM Model Architecture

The model architecture:

```
Review Text

      ↓

Tokenizer

      ↓

Embedding Layer

      ↓

LSTM Layer

      ↓

Dense Layer

      ↓

Sigmoid Output

      ↓

Sentiment Prediction

```

---

## Model Configuration

| Layer | Configuration |
|------|---------------|
| Embedding | Input Size: 5000, Output Dimension: 128 |
| LSTM | 128 Units |
| Dropout | 0.2 |
| Dense | Sigmoid Activation |

---

# Training Parameters

| Parameter | Value |
|-----------|-------|
| Optimizer | Adam |
| Loss Function | Binary Crossentropy |
| Epochs | 5 |
| Batch Size | 64 |
| Maximum Sequence Length | 300 |

---

# Model Output Files

After training, the following files are generated:

## movie_review_model.h5

Contains the trained LSTM model.

Load:

```python
from tensorflow.keras.models import load_model

model = load_model("movie_review_model.h5")
```

---

## tokenizer.pkl

Contains the trained tokenizer.

Load:

```python
import joblib

tokenizer = joblib.load("tokenizer.pkl")
```

---

# Streamlit Web Application

The project includes a web interface built using Streamlit.

The application allows users to:

- Enter a movie review
- Analyze sentiment
- View positive probability
- View negative probability
- Get final prediction

---

# Running Streamlit App

After training the model and generating:

```
movie_review_model.h5
tokenizer.pkl
```

Run:

```bash
streamlit run app.py
```

The application will open in your browser.

---

# Streamlit Application Workflow

```
User enters movie review

          ↓

Text preprocessing

          ↓

Tokenizer conversion

          ↓

Sequence padding

          ↓

LSTM Model Prediction

          ↓

Probability Calculation

          ↓

Positive / Negative Result

```

---

# Application Output Example

Input:

```
This movie was excellent. The acting and story were amazing.
```

Output:

```
Positive Sentiment Probability: 96.25%

Negative Sentiment Probability: 3.75%

Prediction: Positive
```

---

Input:

```
The movie was boring and a waste of time.
```

Output:

```
Positive Sentiment Probability: 8.42%

Negative Sentiment Probability: 91.58%

Prediction: Negative
```

---

# Applications

This project can be used for:

- Movie review classification
- Customer feedback analysis
- Product review analysis
- Social media sentiment monitoring
- Opinion mining
- Brand reputation analysis

---




# How the Complete System Works

```
Dataset

   ↓

Text Cleaning

   ↓

Tokenization

   ↓

LSTM Training

   ↓

Saved Model

   ↓

Streamlit Application

   ↓

User Review Input

   ↓

Sentiment Prediction

```
