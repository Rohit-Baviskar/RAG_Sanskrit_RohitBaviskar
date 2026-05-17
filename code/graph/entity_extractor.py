
import re

def extract_entities(text):
    words = re.findall(r'\w+', text)
    return list(set(words))
