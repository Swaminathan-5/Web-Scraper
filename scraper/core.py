import random
import requests
from bs4 import BeautifulSoup
from .utils import filter_duplicates, filter_by_keyword, get_random_user_agent

def run_scraper(config, site, keyword, max_headlines):
    sources = config["news_sources"]
    if site:
        sites = [site]
    else:
        sites = sources.keys()
    all_headlines = []
    for s in sites:
        src = sources[s]
        headers = {"User-Agent": get_random_user_agent(config)}
        proxies = random.choice(config["proxies"]["list"]) if config["proxies"]["enabled"] else None
        resp = requests.get(src["url"], headers=headers, proxies=proxies, timeout=10)
        soup = BeautifulSoup(resp.text, "html.parser")
        items = []
        for tag in soup.select(src["headline_selector"]):
            headline = tag.get_text(strip=True)
            link_parent = tag.find_parent(src["link_selector"].split('.')[-1])
            link = link_parent.get("href") if link_parent else ""
            if link and not link.startswith("http"):
                link = src["link_prefix"] + link
            items.append({"site": s, "headline": headline, "link": link})
        items = filter_by_keyword(items, keyword)
        items = filter_duplicates(items)
        all_headlines.extend(items[:max_headlines])
    return all_headlines