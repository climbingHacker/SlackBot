import os
import truststore
truststore.inject_into_ssl()
from slack_bolt import App
from slack_bolt.adapter.socket_mode import SocketModeHandler
from dotenv import load_dotenv
import json

load_dotenv()

# Initializes your app with your bot token and socket mode handler
app = App(token=os.environ.get("SLACK_BOT_TOKEN"))

@app.event("member_joined_channel")
def channel_join(event, say):
    if event['channel'] == os.environ.get("CHANNEL_ID"):
        say(f"Hi <@{event['user']}>!\nWelcome to <#{os.environ.get('CHANNEL_ID')}> this is the place where <@{os.environ.get('USER_ID')}> talks about their Projects and random stuff.")

@app.message("hello")
def message_hello(message, say):
    # say() sends a message to the channel where the event was triggered
    say(f"Hey there <@{message['user']}>!")

@app.command("/echo")
def repeat_text(ack, respond, command):
    # Acknowledge command request
    ack()
    respond(f"{command['text']}")

@app.command("/send-to-mika")
def repeat_text(ack, respond, command):
    ack()
    app.client.chat_postMessage(
        channel = os.environ.get("USER_ID"),
        text = command["text"]
    )
    
@app.event("app_home_opened")
def handle_app_home_opened_events(event, body):
    print(event)
    if event['tab'] == "home":
        app.client.chat_postMessage(
            channel = event['user'],
            text = "Hey are you trying to stalk me?"
        )
    if event['tab'] == "messages":
        app.client.chat_postMessage(
            channel = event['user'],
            text = f"Hi <@{event['user']}>!\nSo you want to read what I wrote."
        )
def main():
    SocketModeHandler(app, os.environ["SLACK_APP_TOKEN"]).start()
# Start your app
if __name__ == "__main__":
    main()
    