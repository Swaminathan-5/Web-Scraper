import yagmail

def send_email_notification(config, headlines):
    if not headlines:
        return
    yag = yagmail.SMTP(config["email"]["smtp_user"], config["email"]["smtp_password"])
    subject = "Latest News Headlines"
    body = "\n\n".join([f"{h['headline']}\n{h['link']}" for h in headlines])
    yag.send(config["email"]["to_email"], subject, body)