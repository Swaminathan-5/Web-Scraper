import argparse
import requests
from bs4 import BeautifulSoup
from datetime import datetime
import csv
import json
import sys

NEWS_SITES = {
    "bbc": {
        "url": "https://www.bbc.com/news",
        "headline_selector": "h3.gs-c-promo-heading__title",
        "link_selector": "a.gs-c-promo-heading",
        "link_prefix": "https://www.bbc.com"
    },
    "cnn": {
        "url": "https://edition.cnn.com/world",
        "headline_selector": "span.container__headline-text",
        "link_selector": "a.container__link",
        "link_prefix": "https://edition.cnn.com"
    },
    "reuters": {
        "url": "https://www.reuters.com/world",
        "headline_selector": "h2.story-title, h3.story-title, h3.story-card__headline__text",
        "link_selector": "a.story-title, a.story-card__headline__link",
        "link_prefix": "https://www.reuters.com"
    }
}

def fetch_headlines(site, keyword=None, max_headlines=20):
    if site not in NEWS_SITES:
        print(f"Site '{site}' not supported.")
        return []

    site_info = NEWS_SITES[site]
    try:
        response = requests.get(site_info["url"], timeout=10)
        response.raise_for_status()
    except Exception as e:
        print(f"Error fetching the page: {e}")
        return []

    soup = BeautifulSoup(response.text, "html.parser")
    headlines = []
    seen = set()

    headline_tags = soup.select(site_info["headline_selector"])
    link_tags = soup.select(site_info["link_selector"])

    for tag, link_tag in zip(headline_tags, link_tags):
        headline = tag.get_text(strip=True)
        link = link_tag.get("href")
        if not link.startswith("http"):
            link = site_info["link_prefix"] + link
        if keyword and keyword.lower() not in headline.lower():
            continue
        if (headline, link) in seen:
            continue
        seen.add((headline, link))
        headlines.append({
            "headline": headline,
            "link": link
        })
        if len(headlines) >= max_headlines:
            break
    return headlines

def save_to_file(headlines, filename, fmt, timestamp):
    if fmt == "text":
        with open(filename, "w", encoding="utf-8") as f:
            f.write(f"Scraped at: {timestamp}\n\n")
            for i, h in enumerate(headlines, 1):
                f.write(f"{i}. {h['headline']}\n   {h['link']}\n")
    elif fmt == "csv":
        with open(filename, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["Timestamp", "Headline", "Link"])
            for h in headlines:
                writer.writerow([timestamp, h['headline'], h['link']])
    elif fmt == "json":
        data = {
            "timestamp": timestamp,
            "headlines": headlines
        }
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
    else:
        print(f"Unknown format: {fmt}")

def print_headlines(headlines, timestamp):
    print(f"\nScraped at: {timestamp}\n")
    for i, h in enumerate(headlines, 1):
        print(f"{i}. {h['headline']}\n   {h['link']}")

def main():
    parser = argparse.ArgumentParser(description="Enhanced News Headlines Web Scraper")
    parser.add_argument("--site", choices=NEWS_SITES.keys(), default="bbc", help="News site to scrape")
    parser.add_argument("--keyword", help="Filter headlines by keyword")
    parser.add_argument("--output", help="Output file name")
    parser.add_argument("--format", choices=["text", "csv", "json"], default="text", help="Output format")
    parser.add_argument("--max", type=int, default=20, help="Maximum number of headlines")
    args = parser.parse_args()

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    headlines = fetch_headlines(args.site, args.keyword, args.max)

    if not headlines:
        print("No headlines found.")
        sys.exit(1)

    print_headlines(headlines, timestamp)

    if args.output:
        save_to_file(headlines, args.output, args.format, timestamp)
        print(f"\nSaved {len(headlines)} headlines to '{args.output}'.")

if __name__ == "__main__":
    main()