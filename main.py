from dotenv import load_dotenv
import os
load_dotenv()

from slack_bolt import App
from slack_bolt.adapter.socket_mode import SocketModeHandler
import requests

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

@app.command("/wanna-see-the-time")
def show_time(ack, say, command):
    ack()
    try:
        raw_response = requests.get(f"https://time-api.ereninki.dino.icu/api/v1/time?timezone={str(command["text"]).strip()}&api_key={os.getenv("TIME_API_KEY")}")
    except Exception as e:
        say(f"sorry there's an error: {e}")

    json_response = raw_response.json()
    if json_response["hour"] < 10:
        json_response["hour"] = "0" + str(json_response["hour"])
    if json_response["minute"] < 10:
        json_response["minute"] = "0" + str(json_response["minute"])
    say(f"the hour in *{str(command["text"]).strip()}* is *{json_response["hour"]}:{json_response["minute"]}!!*")

@app.command("/your-information")
def users_information(ack, respond, command, client):
    ack()

    users_information = client.users_info(user=command.get("user_id"))
    user = users_information.get("user", {})
    profile = user.get("profile", {})

    users_real_name = user.get("real_name")
    display_name = profile.get("display_name")
    timezone = user.get("tz")
    title = profile.get("status_text")

    if title == None:
        title = "*No status text*"

    if timezone == None:
        timezone = "*Doesnt say*"

    if display_name == None:
        display_name = "*Doesnt say*"

    if users_real_name == None:
        users_real_name = "*Doesnt say*"

    respond(f"Haii!! :hii:\nYou: *<@{command.get("user_id")}>*\nYour Slack ID: *{command.get("user_id")}*\nYour name: *{users_real_name}*\nYour display name: *{display_name}*\nYour timezone: *{timezone}*\nUser's status text: *{title}* {profile.get("status_emoji")}")

if __name__ == "__main__":
    handler = SocketModeHandler(app, os.getenv("BOT_APP_TOKEN"))
    handler.start()