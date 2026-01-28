import speech_recognition as sr
import webbrowser
import pyttsx3
import time
import musiclib
from openai import OpenAI

r = sr.Recognizer()
engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()
    time.sleep(0.5)

def aiProcess(command):
    client = OpenAI()
    response = client.responses.create(
        model="gpt-5-nano",
        input=command
    )

    print(response.output_text)

def processCommand(c):  
    print("Command:", c)
    if "google" in c.lower():
        speak("Opening Google")
        webbrowser.open_new_tab("https://www.google.com")
    elif "brave" in c.lower():
        speak("Opening Brave")
        webbrowser.open_new_tab("https://www.brave.com")
    elif "youtube" in c.lower():
        speak("Opening Youtube")
        webbrowser.open_new_tab("https://www.youtube.com")
    elif c.lower().startswith("play"):
       song = c.lower().replace("play ", "")
       if song in musiclib.music:
        webbrowser.open(musiclib.music[song])
       else:
        speak("Song not found")
    else:
        # let openai handle the request
        output = aiProcess(c)
        speak(output)
        
          


if __name__ == "__main__":
    speak('initializing jarvis.........')
    
    while True:
        try:
            with sr.Microphone() as source:
                print("LISTENING....")
                r.adjust_for_ambient_noise(source, duration=0.5)
                audio = r.listen(source)   # removed phrase_time_limit

            word = r.recognize_google(audio)
            print("Heard wake word:", word)

            if word.lower() == "jarvis":
                speak("yaa")
                with sr.Microphone() as source:
                    print("Jarvis active...")
                    r.adjust_for_ambient_noise(source, duration=0.5)
                    audio = r.listen(source)
                    command = r.recognize_google(audio)
                    
                    processCommand(command)

        except sr.UnknownValueError:
            print("Could not understand audio")
        except Exception as e:
            print("Error:", e)

 