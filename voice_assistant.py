import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser
import requests
import os

engine = pyttsx3.init()
engine.setProperty('rate', 150)
engine.setProperty('volume', 1.0)

def speak(text):
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()

def listen():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.adjust_for_ambient_noise(source, duration=1)
        try:
            audio = r.listen(source, timeout=5, phrase_time_limit=5)
        except:
            return ""
    try:
        command = r.recognize_google(audio, language="en-IN")
        print("You said:", command)
        return command.lower()
    except sr.UnknownValueError:
        print("Couldn't understand")
        return ""
    except sr.RequestError:
        print("Check your internet")
        return ""

def get_weather(city):
    api_key = "b8eb7d401cf8973ee9acf2bbd823ee67"  
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
    try:
        res = requests.get(url)
        data = res.json()
        if data["cod"] == 200:
            temp = data["main"]["temp"]
            desc = data["weather"][0]["description"]
            speak(f"In {city}, it's {temp}°C with {desc}")
        else:
            speak("I couldn't find that city.")
    except:
        speak("Weather service not reachable.")

def save_note(note):
    with open("notes.txt", "a") as f:
        f.write(note + "\n")
    speak("Note saved!")

def get_user_name():
    if os.path.exists("user.txt"):
        with open("user.txt", "r") as f:
            name = f.read().strip()
            if name:
                return name
    speak("Hi! What's your name?")
    while True:
        name = listen()
        if name:
            with open("user.txt", "w") as f:
                f.write(name)
            return name
        else:
            speak("I didn't catch that. Can you repeat?")

def main():
    name = get_user_name()
    speak(f"Hello {name}! Ready to assist you.")
    
    while True:
        command = listen()
        if not command:
            continue
        
        if "hello" in command or "hi" in command:
            speak(f"Hey {name}!")
        elif "time" in command:
            now = datetime.datetime.now().strftime("%H:%M")
            speak(f"Current time is {now}")
        elif "date" in command:
            today = datetime.datetime.now().strftime("%d %B %Y")
            speak(f"Today's date is {today}")
        elif "search" in command:
            query = command.replace("search", "").strip()
            if not query:
                speak("What do you want me to search?")
                query = listen()
            if query:
                webbrowser.open(f"https://www.google.com/search?q={query}")
                speak(f"Searching for {query}")
        elif "weather" in command:
            speak("Which city?")
            city = listen()
            if city:
                get_weather(city)
        elif "note" in command or "take note" in command:
            speak("What should I note down?")
            note = listen()
            if note:
                save_note(note)
        elif "bye" in command or "exit" in command:
            speak("Goodbye! Take care.")
            break
        else:
            speak("I can't do that yet.")

if __name__ == "__main__":
    main()