from flask import Flask, render_template_string, jsonify
import requests
from bs4 import BeautifulSoup
import os

app = Flask(__name__)

BATTLELOG_URL = "https://battlelog.battlefield.com/bf4/servers/show/ps4/872e1801-a7e5-42e4-b466-5cb6c9eb8d0e/L150-WELCOME-TO-HELL-1EU-H-A-R-D-C-O-R-E/"

HTML = """
<!DOCTYPE html>
<html dir="rtl" lang="ar">
<head>
  <meta charset="UTF-8">
  <title>L150 Control</title>
  <style>
    body {background:#0a0a0a; color:#00ff00; font-family:Arial; text-align:center; padding-top:80px;}
    h1 {font-size:45px; color:#ff0000; text-shadow: 0 0 10px #ff0000;}
    .btn {background:#00ff00; color:#000; padding:20px 50px; border:none; font-size:22px; font-weight:bold; border-radius:12px; margin:15px;}
  </style>
  <script>
    setInterval(() => {
      fetch('/players').then(r => r.json()).then(data => {
        document.getElementById('players').innerText = 'اللاعبين اونلاين: ' + data.count + '/64'
        document.getElementById('status').innerText = 'الحالة: ' + data.status
      })
    }, 5000)
    window.onload = () => { fetch('/players').then(r => r.json()).then(data => {
        document.getElementById('players').innerText = 'اللاعبين اونلاين: ' + data.count + '/64'
        document.getElementById('status').innerText = 'الحالة: ' + data.status
      })}
  </script>
</head>
<body>
  <h1>L150 WELCOME TO HELL</h1>
  <p id="status">الحالة: جاري التحميل...</p>
  <button class="btn" id="players">اللاعبين اونلاين: 0/64</button>
  <button class="btn">الحماية: مفعلة ✅</button>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML)

@app.route("/players")
def players():
    try:
        headers = {'User-Agent': 'Mozilla/5.0'}
        r = requests.get(BATTLELOG_URL, headers=headers, timeout=5)
        soup = BeautifulSoup(r.text, 'html.parser')
        players_text = soup.find('span', {'class': 'server-info-players-count'}).text.strip()
        current, max_players = players_text.split('/')
        status = "السيرفر شغال 🔥"
        if int(current) == 0: status = "السيرفر فاضي"
    except:
        current = 0
        status = "السيرفر اوفلاين ❌"
    return jsonify({"count": current, "status": status})

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)