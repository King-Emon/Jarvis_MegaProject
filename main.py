# Packages:
# pip install speechrecognition pyaudio
# pip install setuptools
# pip install pocketsphinx
import speech_recognition as sr # মাইক্রোফোনের মাধ্যমে মানুষের কথা শুনে তা টেক্সটে রূপান্তর করে।
import webbrowser # প্রোগ্রাম রান করলে অটোমেটিক ব্রাউজারে গুগল ওপেন হবে।
import pyttsx3 # Text to speech
import musicLibrary
import requests
from openai import OpenAI
from gtts import gTTS
import pygame
import os

recognizer = sr.Recognizer()
engine = pyttsx3.init()
newsapi = "fa2b6f2e6d5d4489945761642b5214b9"

def speak_old(text):
  engine.say(text)
  engine.runAndWait()

def speak(text):
  tts = gTTS(text)
  tts.save('temp.mp3')

  # Initialize pygame mixer
  pygame.mixer.init()

  # Load the MP3 file
  pygame.mixer.music.load("temp.mp3")

  # Play the music (loops=0 means play once, loops=-1 means loop forever)
  pygame.mixer.music.play(loops=0)

  # Keep the program running while music plays
  while pygame.mixer.music.get_busy():
      pygame.time.Clock().tick(10)

  pygame.mixer.music.unload()
  os.remove("temp.mp3")


def aiProcess(command):
  client = OpenAI(api_key="",
  )

  completion = client.chat.completions.create(
  model="gpt-3.5-turbo",
  messages=[
    {"role": "system", "content": "You are a virtual assistant named jarvis skilled in general tasks like Alexa and Google Cloud.Give short resposes please"},
    {"role": "user", "content": command}
  ]
  )

  return(completion.choices[0].message.content)


def processCommand(c):
    if "open google" in c.lower():
      webbrowser.open("https://google.com")
    elif "open facebook" in c.lower():
      webbrowser.open("https://facebook.com")
    elif "open youtube" in c.lower():
      webbrowser.open("https://youtube.com")
    elif "open linkedin" in c.lower():
      webbrowser.open("https://linkedin.com")
    elif c.lower().startswith("play"):
      song = c.lower().split(" ")[1]
      link = musicLibrary.music[song]
      webbrowser.open(link)
    elif "news" in c.lower():
      # r = requests.get(f"https://newsapi.org/v2/top-headlines?country=us&apiKey={newsapi}")
      r = requests.get("https://newsapi.org/v2/top-headlines?country=us&apiKey=fa2b6f2e6d5d4489945761642b5214b9")
      # Check if the request was successful
      if r.status_code == 200:
          data = r.json()
          
          # print headlines
          articles = data.get("articles", [])
          for article in articles:
             speak(article['title'])
    else:
       # Let openAI handle the request
       output = aiProcess(c)
       speak(output)
   
if __name__ == "__main__":
  speak("Initializing Jarvis...")
  while True:
    # Listen for the wake word "Jarvis"
    # obtain audio from the microphone
    r = sr.Recognizer()

    print("recognizing...")
    try:
        with sr.Microphone() as source:
          print("Listening....")
          audio = r.listen(source, timeout=2, phrase_time_limit=1)
        #Google command
        word = r.recognize_google(audio)
        if word.lower() == "hello":
          speak("Ya")
          # Listen for command
          with sr.Microphone() as source:
            print("Jarvis Active...")
            audio = r.listen(source)
            command = r.recognize_google(audio)

            processCommand(command)

    except Exception as e:
        print("Error; {0}".format(e))