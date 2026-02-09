import requests
import json

# Aapki API Key
API_KEY = "AIzaSyBH1ZtZlvBxhynHo2eb3NFH6wVHRYOXSYo"
URL = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key={API_KEY}"

def ask_gemini():
    print("\n" + "="*30)
    print("   JARVIS HYPER-AI ONLINE   ")
    print("="*30)
    
    query = input("Boss Sumit, kya puchna hai? ")
    
    if not query.strip(): return

    print("Jarvis: Thinking...")

    headers = {'Content-Type': 'application/json'}
    data = {
        "contents": [{"parts": [{"text": f"You are Jarvis, a loyal AI for Boss Sumit. Answer briefly: {query}"}]}]
    }

    try:
        response = requests.post(URL, headers=headers, data=json.dumps(data))
        result = response.json()
        
        # AI ka jawab nikalna
        answer = result['candidates'][0]['content']['parts'][0]['text']
        print(f"\nJARVIS: {answer}")
        
    except Exception as e:
        print(f"\nJarvis: Error aa gaya Boss! Shayad key ya network issue hai.")

if __name__ == "__main__":
    ask_gemini()
    
