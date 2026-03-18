import re

def clean_text(text):
    text = text.lower()  # convert to lowercase
    text = re.sub(r'[^a-zA-Z ]', ' ', text)  # remove symbols & numbers
    text = re.sub(r'\s+', ' ', text)  # remove extra spaces
    return text.strip()