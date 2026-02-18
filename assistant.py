import pyttsx3
import speech_recognition as sr
import datetime
import pyaudio
import wikipedia
import webbrowser
import os
import sys

def speak(text):
    print(f"Assistant: {text}")
    new_engine = pyttsx3.init("sapi5")
    voices = new_engine.getProperty("voices")
    new_engine.setProperty("voice", voices[0].id)
    new_engine.setProperty("rate", 170)
    
    new_engine.say(text)
    new_engine.runAndWait()
    new_engine.stop()
    del new_engine

def wish_user():
    hour = datetime.datetime.now().hour

    if hour < 12:
        speak("Good Morning")
    elif hour < 18:
        speak("Good Afternoon")
    else:
        speak("Good Evening")

    speak("I am Your Voice Assitant.How can I help You?")        

def take_command():
    recognizer = sr.Recognizer()

    with sr.Microphone() as source:
        print("Listening...")
        recognizer.pause_threshold = 1
        audio = recognizer.listen(source)

    try:
        print("Recognizing...")
        query = recognizer.recognize_google(audio, language = "en-PK")
        print("User: ", query)
        return query.lower()

    except:
        speak("Sorry, I didn't understand. Please say that again.")
        return ""

def run_assistant():
    wish_user()

    while True:
        query = take_command()
        
        if "wikipedia" in query:
            speak("Searching Wikipedia...")
            topic = query.replace("wikipedia","")
            try:
                result = wikipedia.summary(topic,sentences = 2)
                speak(result)
            except:
                speak("Sorry, I could not find anything on Wikipedia.")

        elif "open youtube" in query:
            webbrowser.open("https://www.youtube.com")
            speak("opening youtube")
        elif "open google" in query:
            webbrowser.open("https://www.google.com")
            speak("opening google")
        elif "open gmail" in query:
            webbrowser.open("https://mail.google.com")    
            speak("opening gmail")
        elif "search" in query:
            speak("what should I search?")
            search_query = take_command()
            webbrowser.open(f"https://www.google.com/search?q={search_query}")
            speak("Here are the search results")
        elif "time" in query:
            current_time = datetime.datetime.now().strftime("%I:%M %p")
            speak(f"The current time is {current_time}")    
        elif "date" in query:
            today = datetime.datetime.today()
            speak(f"Today date is {today}") 
        elif "open notepad" in query:
            os.system("notepad")
            speak("opening notepad")
        elif 'shutdown' in query:
            speak("Shutting down the system")
            os.system("shutdown /s /t 5")
        elif 'restart' in query:
            speak("Restarting the system")
            os.system("shutdown /r /t 5")    
        elif 'exit' in query or 'stop' in query or 'quit' in query:
            speak("Goodbye! Have a nice day.")
            sys.exit()
if __name__ == "__main__":
    run_assistant()            

