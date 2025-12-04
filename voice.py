from chatterbot import ChatBot
from chatterbot.trainers import ChatterBotCorpusTrainer
import pyttsx3
import speech_recognition as sr

# Initialize text-to-speech engine
engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

# Initialize the ChatBot
chatbot = ChatBot('VoiceAssistant')
trainer = ChatterBotCorpusTrainer(chatbot)
trainer.train("chatterbot.corpus.english")  # You can also add more languages if needed

def listen():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)
    try:
        command = recognizer.recognize_google(audio)
        print("You said:", command)
        return command.lower()
    except sr.UnknownValueError:
        print("Sorry, I didn't catch that.")
        return None
    except sr.RequestError:
        print("Service is unavailable.")
        return None

def get_response(command):
    response = chatbot.get_response(command)
    return response

# Main loop to keep the assistant running
while True:
    command = listen()
    if command:
        if "exit" in command:
            speak("Goodbye!")
            break
        response = get_response(command)
        speak(str(response))
