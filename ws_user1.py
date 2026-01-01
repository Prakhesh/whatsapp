import requests
import websocket
import json
import threading

LOGIN_URL = "http://127.0.0.1:8081/auth/login"

USERNAME = "user1"
PASSWORD = "1234"
USER_ID = 1
TO_USER_ID = 2   # user2

# ---------------- LOGIN ----------------
res = requests.post(
    LOGIN_URL,
    data={"username": USERNAME, "password": PASSWORD}
)
res.raise_for_status()

token = res.json()["access_token"]
print("🔑 Token received for User1")

# ---------------- WS CONNECT ----------------
ws = websocket.WebSocket()
ws.connect(f"ws://127.0.0.1:8081/ws/chat?token={token}")
print("✅ Connected to WebSocket as User1")

# ---------------- RECEIVE THREAD ----------------
def receive_messages():
    while True:
        try:
            msg = ws.recv()
            data = json.loads(msg)
            print(f"\n⬅ User{data['from']} ➜ {data['message']}")
            print("User1 ➜ ", end="")
        except:
            break

threading.Thread(target=receive_messages, daemon=True).start()

# ---------------- SEND LOOP ----------------
try:
    while True:
        text = input("User1 ➜ ")
        ws.send(json.dumps({
            "to": TO_USER_ID,
            "message": text
        }))
except KeyboardInterrupt:
    print("\n❌ Exiting...")
    ws.close()
