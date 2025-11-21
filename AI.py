import speech_recognition as sr
import webbrowser
import pyttsx3
from googletrans import Translator
import requests

# ---------------------------
# YOUR DEEPSEEK R1 API KEY
# ---------------------------
DEEPSEEK_API_KEY = "sk-57df7963e07d43a5b242871e6fdb2c62"

DEEPSEEK_URL = "https://api.deepseek.com/v1/chat/completions"

# Initialize engines
recognizer = sr.Recognizer()
engine = pyttsx3.init()
translator = Translator()


# ---------- SPEAK FUNCTION ----------
def speak(text):
    print("Jarvis:", text)
    engine.say(text)
    engine.runAndWait()


# ---------- DEEPSEEK API QUERY ----------
def ask_deepseek(query):
    """Send query to DeepSeek R1 API and return its response"""
    try:
        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {DEEPSEEK_API_KEY}"
        }

        data = {
            "model": "deepseek-chat",
            "messages": [
                {"role": "system", "content": "You are Jarvis, an AI assistant."},
                {"role": "user", "content": query}
            ]
        }

        response = requests.post(DEEPSEEK_URL, json=data, headers=headers)
        result = response.json()

        return result["choices"][0]["message"]["content"]

    except Exception as e:
        return f"Error fetching information: {str(e)}"


# ---------- HANDLE COMMAND ----------
def processCommand(cmd):
    cmd = cmd.lower()

    if "open google" in cmd:
        webbrowser.open("https://google.com")
        speak("Opening Google.")
        return

    elif "open youtube" in cmd:
        webbrowser.open("https://youtube.com")
        speak("Opening YouTube.")
        return

    elif "open github" in cmd:
        webbrowser.open("https://github.com")
        speak("Opening GitHub.")
        return

    elif "open hackerrank" in cmd:
        webbrowser.open("https://www.hackerrank.com")
        speak("Opening HackerRank.")
        return

    elif "open whatsapp" in cmd:
        webbrowser.open("https://www.whatsapp.com")
        speak("Opening WhatsApp.")
        return

    elif "exit" in cmd or "quit" in cmd:
        speak("Goodbye sir!")
        exit()

    # Otherwise → Ask DeepSeek for real-time intelligent answer
    else:
        speak("Let me check that for you...")
        answer = ask_deepseek(cmd)
        speak(answer)


# ---------- LISTEN FUNCTION ----------
def listen(language="hi-IN"):
    with sr.Microphone() as source:
        recognizer.adjust_for_ambient_noise(source)
        print("Listening...")
        audio = recognizer.listen(source)

    try:
        text = recognizer.recognize_google(audio, language=language)
        return text
    except:
        return ""


# ---------- MAIN LOOP ----------
if __name__ == "__main__":
    speak("Initializing Jarvis ...")

    while True:
        print("\nSay 'Jarvis' to activate.")
        wake_word = listen(language="hi-IN")   

        if wake_word.lower() == "jarvis":
            speak("Yes sir, how can I help you?")

            command = listen(language="hi-IN")
            print("You said:", command)

            
            translated = translator.translate(command, dest="en").text

            processCommand(translated)

