import spacy

nlp = spacy.load("en_core_web_sm")

def summarize_headlines(headlines):
    for h in headlines:
        doc = nlp(h["headline"])
        # This is just a placeholder; for real summarization use transformers
        h["summary"] = doc.text
        h["topic"] = doc.ents[0].label_ if doc.ents else "General"
    return headlines