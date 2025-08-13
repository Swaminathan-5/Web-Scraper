import argparse
import logging
import yaml
from scraper.core import run_scraper
from database.models import setup_db
from nlp.summarize import summarize_headlines
from notifications.emailer.py import send_email_notification
from notifications.push import send_push_notification
from scheduler.tasks import start_scheduler

def load_config():
    with open("config.yaml") as f:
        return yaml.safe_load(f)

def main():
    config = load_config()
    setup_db(config["database"]["uri"])

    parser = argparse.ArgumentParser(description="Advanced News Headlines Web Scraper")
    parser.add_argument("--site", choices=config["news_sources"].keys(), help="News site to scrape")
    parser.add_argument("--keyword", help="Keyword filter for headlines")
    parser.add_argument("--output", help="Output filename")
    parser.add_argument("--format", choices=["text", "csv", "json"], default="text")
    parser.add_argument("--max", type=int, default=20, help="Max headlines")
    parser.add_argument("--summarize", action="store_true", help="Summarize headlines")
    parser.add_argument("--schedule", action="store_true", help="Run as scheduled task")
    args = parser.parse_args()

    if args.schedule or config.get("scheduler", {}).get("enabled", False):
        start_scheduler(config)
        return

    headlines = run_scraper(config, args.site, args.keyword, args.max)
    if args.summarize or config["nlp"].get("summarize", False):
        headlines = summarize_headlines(headlines)
    # Save/export logic here...

    if config["email"]["enabled"]:
        send_email_notification(config, headlines)
    if config["push"]["enabled"]:
        send_push_notification(config, headlines)

if __name__ == "__main__":
    main()