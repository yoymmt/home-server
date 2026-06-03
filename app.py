from flask import Flask
from datetime import datetime
import socket
import subprocess

app = Flask(__name__)

def run_cmd(cmd):
    try:
        return subprocess.check_output(cmd, shell=True, text=True).strip()
    except Exception:
        return "取得できません"

@app.route("/")
def home():
    return status()

@app.route("/status")
def status():
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    hostname = socket.gethostname()
    uptime = run_cmd("uptime -p")
    temp = run_cmd("vcgencmd measure_temp")
    disk = run_cmd("df -h / | tail -1 | awk '{print $5}'")

    return f"""
    <html>
    <head>
        <meta charset="utf-8">
        <title>Nagoya Home Server</title>
    </head>
    <body style="font-family: sans-serif; text-align: center; margin-top: 80px;">
        <h1>名古屋サーバー正常動作中</h1>
        <p>時刻: {now}</p>
        <p>ホスト名: {hostname}</p>
        <p>稼働時間: {uptime}</p>
        <p>CPU温度: {temp}</p>
        <p>ディスク使用率: {disk}</p>
    </body>
    </html>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)
