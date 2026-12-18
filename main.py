import os
from slack_bolt import App
from slack_bolt.adapter.socket_mode import SocketModeHandler
from dotenv import load_dotenv
import json

load_dotenv()

# Initializes your app with your bot token and socket mode handler
app = App(token=os.environ.get("SLACK_BOT_TOKEN"))


def main():
    SocketModeHandler(app, os.environ["SLACK_APP_TOKEN"]).start()
# Start your app
if __name__ == "__main__":
    main()
    