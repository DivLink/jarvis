import pyttsx3
import speech_recognition as sr
import webbrowser
import datetime
import time
import random

# Initialize voice engine with Iron Man-style voice
engine = pyttsx3.init()
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id)  # Try different IDs if voice not cool enough
engine.setProperty('rate', 175)  # Speaking rate

def speak(text):
    print(f"Jarvis: {text}")
    engine.say(text)
    engine.runAndWait()

def random_response(trigger):
    responses = {
        'greeting': [
            "Greetings sir, ready for action.",
            "Online and fully operational.",
            "Jarvis at your service, how may I assist?"
        ],
        'youtube': [
            "Loading YouTube for some entertainment.",
            "Accessing YouTube. Enjoy, sir.",
            "Opening YouTube, you might find this interesting."
        ],
        'time': [
            "Let me fetch that. It's",
            "Time synced with global server. The current time is",
            "According to my internal clock, it's"
        ],
        'shutdown': [
            "Powering down. Stay sharp, sir.",
            "Shutting systems. Until next time.",
            "Deactivating. Call if you need me again."
        ],
        'error': [
            "Sorry, I didn’t catch that. Could you repeat?",
            "My audio receptors didn’t process that clearly.",
            "Apologies sir, ambient noise interfered. Say it again?"
        ]
    }
    return random.choice(responses.get(trigger, ["Affirmative."]))

def listen_command(retries=3):
    recognizer = sr.Recognizer()

    with sr.Microphone() as source:
        print("Initializing audio calibration...")
        recognizer.adjust_for_ambient_noise(source, duration=2)
        recognizer.energy_threshold = 500
        recognizer.dynamic_energy_threshold = True
        recognizer.dynamic_energy_adjustment_ratio = 1.2
        recognizer.pause_threshold = 1.0

        for attempt in range(retries):
            print("Listening for your command...")
            try:
                audio = recognizer.listen(source, timeout=5, phrase_time_limit=6)
                print("Processing audio input...")
                command = recognizer.recognize_google(audio, language='en-US')
                print(f"You said: {command}")
                return command.lower()
            except sr.WaitTimeoutError:
                print("Listening timed out.")
                speak("No command detected. Awaiting input.")
            except sr.UnknownValueError:
                print("Could not understand.")
                speak(random_response('error'))
            except sr.RequestError as e:
                print(f"API error: {e}")
                speak("My connection to the server has failed.")
                return ""
            time.sleep(0.5)
    return ""

def jarvis():
    speak(random_response('greeting'))
    while True:
        command = listen_command()
        if not command:
            continue

        if 'time' in command:
            current_time = datetime.datetime.now().strftime('%I:%M %p')
            speak(f"{random_response('time')} {current_time}")
        elif 'open youtube' in command:
            speak(random_response('youtube'))
            webbrowser.open("https://youtube.com")
        elif 'stop' in command or 'shutdown' in command:
            speak(random_response('shutdown'))
            break
        else:
            speak("I'm not sure how to handle that request, but I’ll learn.")

jarvis()
