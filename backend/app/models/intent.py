from transformers import pipeline

intent_classifier = pipeline(
    "text-classification",
    model="distilbert-base-uncased-finetuned-sst-2-english"
)

def get_intent(text):
    result = intent_classifier(text)[0]
    return result["label"], result["score"]
