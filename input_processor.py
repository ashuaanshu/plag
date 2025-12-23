import nltk
nltk.download("punkt")

from nltk.tokenize import sent_tokenize

def split_text(text: str):
    """
    Split input text into sentences
    """
    sentences = sent_tokenize(text)
    return [s.strip() for s in sentences if len(s.strip()) > 10]
