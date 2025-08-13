from pushbullet import Pushbullet

def send_push_notification(config, headlines):
    if not headlines or not config["push"]["enabled"]:
        return
    pb = Pushbullet(config["push"]["api_key"])
    title = "News Headlines"
    body = "\n".join([f"{h['headline']}" for h in headlines[:5]])
    pb.push_note(title, body)