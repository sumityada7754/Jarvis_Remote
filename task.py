import os

def jarvis_brain():
    print("\n" + "="*30)
    print("      JARVIS AI CHAT      ")
    print("="*30)
    
    # Boss ka sawal
    query = input("Boss Sumit, kya puchna hai? ")
    
    # Jarvis ki smart dictionary (इसे आप जितना चाहें बढ़ा सकते हैं)
    knowledge = {
        "kaise ho": "Main bilkul thik hoon Boss, aapka digital bodyguard jo hoon!",
        "nancy": "Nancy toh bahut hi special hain Boss, unhe khush rakhna aapki zimmedari hai.",
        "purnam devi": "Wo aapki mata ji hain, unka aashirwad hamesha aapke saath rahega.",
        "time": "System clock check kijiye Boss, main har pal aapke saath hoon.",
        "who am i": "Aap Sumit hain, mere Boss aur is system ke creator!"
    }

    # Answer check karna
    found = False
    for key in knowledge:
        if key in query.lower():
            response = knowledge[key]
            print(f"\nJARVIS: {response}")
            # Agar Termux-API hai toh bol kar batayega
            # os.system(f"termux-tts-speak '{response}'")
            found = True
            break
            
    if not found:
        print("\nJARVIS: Maaf kijiye Boss, main is par research kar raha hoon. Kya main Nancy ko call karu?")

jarvis_brain()
