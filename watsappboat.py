import pyautogui
import pyperclip
import time
import requests


OPENROUTER_API_KEY = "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"

last_processed_message = None
time.sleep(3)

pyautogui.click(1176, 1165)
time.sleep(0.5)

while True:
    try:
        time.sleep(3)

        pyautogui.moveTo(741, 211, duration=0.4)
        pyautogui.dragTo(1882, 1058, duration=1, button='left')

        time.sleep(0.3)

        pyperclip.copy("")

        pyautogui.hotkey('ctrl', 'c')
        time.sleep(0.3)

        chat_history = pyperclip.paste()

        pyautogui.click(849, 1086)
        time.sleep(0.2)

        if not chat_history.strip():
            continue

        last_line = chat_history.strip().split("\n")[-1]

        if "Nikhil Sahu:" in last_line:
            continue

        try:
            last_message = last_line.split("] ")[1]
        except:
            last_message = last_line

        if last_message == last_processed_message:
            continue

        print("New Message Detected:", last_message)

        response = requests.post(
            url="https://openrouter.ai/api/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {OPENROUTER_API_KEY}",
                "Content-Type": "application/json",
            },
            json={
                "model": "openai/gpt-3.5-turbo",
                "messages": [
                    {
                        "role": "system",
                        "content": """
You are chatting on WhatsApp.
Reply casually and naturally.
Mirror the user's language.
Hindi → Hindi.
English → English.
Hinglish → Hinglish.
Do NOT include your name.
Do NOT prefix anything.
Short reply only.
"""
                    },
                    {
                        "role": "user",
                        "content": last_message
                    }
                ]
            }
        )

        result = response.json()

        if "choices" not in result:
            print("API Error:", result)
            continue

        ai_reply = result["choices"][0]["message"]["content"].strip()

        if ":" in ai_reply and ai_reply.split(":")[0].lower().startswith("nikhil"):
            ai_reply = ai_reply.split(":", 1)[1].strip()

        print("AI Reply:", ai_reply)

        last_processed_message = last_message

        pyperclip.copy(ai_reply)

        pyautogui.click(849, 1086)
        time.sleep(0.3)

        pyautogui.hotkey('ctrl', 'v')
        time.sleep(0.2)
        pyautogui.press('enter')

    except Exception as e:
        print("Error:", e)