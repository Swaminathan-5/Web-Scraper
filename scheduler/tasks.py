from apscheduler.schedulers.background import BackgroundScheduler
from scraper.core import run_scraper

def scheduled_job(config):
    headlines = run_scraper(config, None, None, 20)
    # ...save to db, send notifications, etc.

def start_scheduler(config):
    scheduler = BackgroundScheduler()
    interval = config["scheduler"].get("interval_minutes", 60)
    scheduler.add_job(lambda: scheduled_job(config), 'interval', minutes=interval)
    print(f"Scheduler started: every {interval} minutes")
    scheduler.start()
    try:
        import time
        while True:
            time.sleep(2)
    except (KeyboardInterrupt, SystemExit):
        scheduler.shutdown()