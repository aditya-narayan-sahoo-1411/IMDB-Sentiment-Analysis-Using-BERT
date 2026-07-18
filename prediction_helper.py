import torch
import torch.nn.functional as F
from transformers import AutoTokenizer, AutoModelForSequenceClassification

MODEL_PATH = "adityasahoo1411/imdb-bert-sentiment"

# Load model and tokenizer only once
tokenizer = AutoTokenizer.from_pretrained(MODEL_PATH)
model = AutoModelForSequenceClassification.from_pretrained(MODEL_PATH)

model.eval()


def predict_sentiment(text):
    """
    Predict sentiment of a movie review.
    Returns:
        sentiment (str)
        confidence (float)
    """

    inputs = tokenizer(
        text,
        return_tensors="pt",
        truncation=True,
        padding=True,
        max_length=256
    )

    with torch.no_grad():
        outputs = model(**inputs)

    probabilities = F.softmax(outputs.logits, dim=1)

    confidence, prediction = torch.max(probabilities, dim=1)

    sentiment = "Positive 😊" if prediction.item() == 1 else "Negative 😞"

    return sentiment, confidence.item()