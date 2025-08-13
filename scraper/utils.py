import random

def filter_by_keyword(headlines, keyword):
    if not keyword:
        return headlines
    return [h for h in headlines if keyword.lower() in h["headline"].lower()]

def filter_duplicates(headlines):
    seen = set()
    filtered = []
    for h in headlines:
        if (h["headline"], h["link"]) not in seen:
            filtered.append(h)
            seen.add((h["headline"], h["link"]))
    return filtered

def get_random_user_agent(config):
    return random.choice(config["user_agents"])