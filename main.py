import os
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
        say(f"Hi <@{event['user']}>!\nWelcome to <#{os.environ.get("CHANNEL_ID")}> this is the place where <@{os.environ.get("USER_ID")}> talks about their Projects and random stuff.")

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
    

def main():
    SocketModeHandler(app, os.environ["SLACK_APP_TOKEN"]).start()
# Start your app
if __name__ == "__main__":
    main()
    