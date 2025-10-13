from flask import Flask
import threading
import time
import requests

app = Flask(__name__)

@app.route('/')
def home():
    return "Bot is running!"

def run():
    app.run(host='0.0.0.0', port=8080)

def ping():
    while True:
        time.sleep(600)
        try:
            requests.get("https://pexels-bot-zvtj.onrender.com")
        except:
            pass

def keep_alive():
    threading.Thread(target=run).start()
    threading.Thread(target=ping).start()


