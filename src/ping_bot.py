import time
import requests

# Render’da deploy qilingan Web Service URL’ingni shu yerga yoz
BOT_URL = "https://dashboard.render.com/web/srv-d3lubc9r0fns73eaocog"  

while True:
    try:
        response = requests.get(BOT_URL)
        print(f"Ping sent, status: {response.status_code}")
    except Exception as e:
        print(f"Error: {e}")
    time.sleep(300)  # 5 daqiqa kutish
