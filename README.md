# 🎬 IMDB Movie Review Sentiment Analysis using BERT

A Streamlit web application that predicts whether an IMDB movie review is **Positive** or **Negative** using a fine-tuned **BERT (bert-base-uncased)** model.

---

## Demo

Enter a movie review and the application predicts its sentiment along with the confidence score.

Example:

Review:
> This movie was absolutely amazing. I loved every minute.

Prediction:
> 😊 Positive

Confidence:
> 98.71%

---

## Features

- Fine-tuned BERT model
- Binary Sentiment Classification
- Confidence Score
- Interactive Streamlit Interface
- Pre-trained model loading
- Fast inference using Hugging Face Transformers

---

## Tech Stack

- Python
- PyTorch
- Hugging Face Transformers
- Streamlit
- IMDB Dataset

---

## Project Structure

```
IMDB-SENTIMENT-ANALYSIS/
│
├── app.py
├── prediction_helper.py
├── requirements.txt
├── README.md 
|── gitignore
|── Notebook

```

---
## Dataset

IMDB Movie Reviews Dataset

- 25,000 Training Reviews
- 25,000 Testing Reviews
- Binary Classification
- Labels:
  - Positive
  - Negative

---


