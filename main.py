from dotenv import load_dotenv
import os
load_dotenv()

from slack_bolt import App
from slack_bolt.adapter.socket_mode import SocketModeHandler

app = App(token=os.getenv("BOT_TOKEN"))

scholerimdub_channel_id = "C0CTXTDPWMU"

@app.event("member_joined_channel")
def member_joined(event, client, say):
    if event["channel"] != scholerimdub_channel_id:
        return

    info = client.conversations_info(channel = scholerimdub_channel_id, include_num_members = True)
    say(channel = scholerimdub_channel_id, text=f"yoo welcome <@{event["user"]}> :hii: now we are {info["channel"].get("num_members")} members!!! :yay:")

@app.event("member_left_channel")
def member_left(event, client, say):
    if event["channel"] != scholerimdub_channel_id:
        return

    info = client.conversations_info(channel= scholerimdub_channel_id, include_num_members = True)
    say(channel = scholerimdub_channel_id, text=f"goodbye <@{event["user"]}> :byee: we are now {info["channel"].get("num_members")} members :hs:")

@app.event("app_mention")
def app_menion(say, body):
    say("yoo wssp hommie :hii: do you need smth?")

if __name__ == "__main__":
    handler = SocketModeHandler(app, os.getenv("BOT_APP_TOKEN"))
    handler.start()