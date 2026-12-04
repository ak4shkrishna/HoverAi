import requests

r = requests.post(
    "http://127.0.0.1:5000/help",
    json={
        "question": "How do I turn on dark mode?",
        "screen_text": "Settings | Wi-Fi | Bluetooth | Display | Battery | Sound",
    },
    timeout=60,
)
print(r.status_code, r.json())
