from transformers import pipeline

summarizer = pipeline("summarization", model="facebook/bart-large-cnn")

def summarize(text, max_len=120, min_len=50):
    return summarizer(text, max_length=max_len, min_length=min_len)[0]["summary_text"]
