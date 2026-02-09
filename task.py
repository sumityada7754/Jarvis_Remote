import requests
import json
import os

API_KEY = "AIzaSyBH1ZtZlvBxhynHo2eb3NFH6wVHRYOXSYo"
# Yahan Model ka naam update kiya hai taaki compatibility error na aaye
URL = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key={API_KEY}"

def speak(text):
    os.system(f"termux-tts-speak '{text}'")

def ask_gemini():
    print("\n" + "="*30)
    print("   JARVIS VOICE AI ONLINE   ")
    print("="*30)
    
    query = input("Boss Sumit, kya puchna hai? ")
    if not query.strip(): return

    print("Jarvis: Thinking...")

    headers = {'Content-Type': 'application/json'}
    # Hamne prompt ko thoda simple kiya hai
    data = {
        "contents": [{"parts": [{"text": query}]}]
    }

    try:
        response = requests.post(URL, headers=headers, json=data)
        result = response.json()
        
        # Agar API mein koi error hoga toh yahan dikhega
        if 'candidates' in result:
            answer = result['candidates'][0]['content']['parts'][0]['text']
            print(f"\nJARVIS: {answer}")
            speak(answer)
        else:
            print(f"Jarvis: Server error - {result.get('error', {}).get('message', 'Unknown Error')}")
    except Exception as e:
        print(f"Jarvis: Connection error!")

if __name__ == "__main__":
    ask_gemini()
    
