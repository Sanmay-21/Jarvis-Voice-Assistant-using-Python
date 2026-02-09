# Speech recognition for voice input
import speech_recognition as sr

# To open websites like Google, YouTube, etc.
import webbrowser

# Offline text-to-speech engine
import pyttsx3

# Custom music library for song links
import musicLibrary

# To fetch news using News API
import requests 

# OpenAI client for AI-based responses
from openai import OpenAI

# Google Text-to-Speech for audio output
from gtts import gTTS 

# To play audio files
import pygame

# For file handling (temporary audio file)
import os

# Initialize speech recognizer and TTS engine
recognizer = sr.Recognizer() 
engine = pyttsx3.init() 

# News API key
newsapi = "<Your Key Here>"


# Old offline speak function (not actively used)
def speak_old(text): 
    engine.say(text)
    engine.runAndWait() 


# Speak function using gTTS and pygame
def speak(text): 
    tts = gTTS(text)
    tts.save('temp.mp3') 

    pygame.mixer.init()
    pygame.mixer.music.load('temp.mp3')
    pygame.mixer.music.play()

    # Wait until audio finishes playing
    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)
    
    pygame.mixer.music.unload()
    os.remove("temp.mp3") 


# Function to process commands using OpenAI
def aiProcess(command):
    client = OpenAI(api_key="<Your Key Here>")

    completion = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "system", "content": "You are a virtual assistant named jarvis skilled in general tasks like Alexa and Google Cloud. Give short responses please"},
            {"role": "user", "content": command}
        ]
    )

    return completion.choices[0].message.content


# Function to execute user commands
def processCommand(c):
    if "open google" in c.lower():
        webbrowser.open("https://google.com")

    elif "open facebook" in c.lower():
        webbrowser.open("https://facebook.com")

    elif "open youtube" in c.lower():
        webbrowser.open("https://youtube.com")

    elif "open linkedin" in c.lower():
        webbrowser.open("https://linkedin.com")

    elif "open instagram" in c.lower():
        webbrowser.open("https://instagram.com")

    

    # Play a song from music library
    elif c.lower().startswith("play"):
        song = c.lower().split(" ")[1] 
        link = musicLibrary.music[song]
        webbrowser.open(link)

    # Fetch and read top news headlines
    elif "news" in c.lower():
        r = requests.get(
            f"https://newsapi.org/v2/top-headlines?country=in&apiKey={newsapi}"
        )
        if r.status_code == 200:
            data = r.json()
            articles = data.get('articles', [])

            for article in articles:
                speak(article['title'])

    # Use AI for any other command
    else:
        output = aiProcess(c)
        speak(output) 


# Main execution block
if __name__ == "__main__":
    speak("Initializing Jarvis....")

    while True:
        r = sr.Recognizer()
        print("recognizing...")

        try:
            # Listen for wake word "Jarvis"
            with sr.Microphone() as source:
                print("Listening...")
                audio = r.listen(source, timeout=3, phrase_time_limit=2)

            word = r.recognize_google(audio)

            if word.lower() == "jarvis":
                speak("Ya")

                # Listen for user command
                with sr.Microphone() as source:
                    print("Jarvis Active...")
                    audio = r.listen(source)

                    command = r.recognize_google(audio)
                    processCommand(command)

        except Exception as e:
            print("Error; {0}".format(e))
