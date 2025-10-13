from flask import Flask
import threading
import time
import requests

app = Flask('')

@app.route('/')
def home():
    return "Bot is running!"

def run():
    app.run(host='0.0.0.0', port=8080)

def ping():
    while True:
        time.sleep(600)  # har 10 daqiqada ping yuboradi
        try:
            requests.get("https://pexels-bot-zvtj.onrender.com")  # BU YERGA O‘Z URL’INGNI QO‘Y
        except:
            pass

threading.Thread(target=run).start()
threading.Thread(target=ping).start()


