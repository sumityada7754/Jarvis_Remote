import requests
import json
import os

# Aapki API Key
API_KEY = "AIzaSyBH1ZtZlvBxhynHo2eb3NFH6wVHRYOXSYo"
URL = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key={API_KEY}"

def speak(text):
    # Termux ko bulwane ka command
    clean_text = text.replace("'", "").replace('"', "")
    os.system(f"termux-tts-speak '{clean_text}'")

def ask_gemini():
    print("\n" + "="*30)
    print("   JARVIS VOICE AI ONLINE   ")
    print("="*30)
    
    speak("Boss Sumit, main taiyaar hoon. Aap kya puchna chahte hain?")
    query = input("Boss Sumit, kya puchna hai? ")
    
    if not query.strip(): return

    print("Jarvis: Thinking...")

    headers = {'Content-Type': 'application/json'}
    data = {
        "contents": [{"parts": [{"text": f"You are Jarvis, a loyal and witty AI for Boss Sumit. Respond in Hindi-English mix. Answer briefly: {query}"}]}]
    }

    try:
        response = requests.post(URL, headers=headers, data=json.dumps(data))
        result = response.json()
        
        # AI ka jawab nikalna
        answer = result['candidates'][0]['content']['parts'][0]['text']
        
        print(f"\nJARVIS: {answer}")
        
        # Ab Jarvis har jawab ko bolega
        speak(answer)
        
    except Exception as e:
        error_msg = "Maaf kijiye Boss, network mein dikkat hai."
        print(f"\nJarvis: {error_msg}")
        speak(error_msg)

if __name__ == "__main__":
    ask_gemini()
    
