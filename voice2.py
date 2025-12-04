import kivy
from kivy.app import App
from kivy.uix.button import Button
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.core.window import Window
from threading import Thread
import os
import json

# Vosk for speech recognition
from vosk import Model, KaldiRecognizer
import pyaudio

# pyttsx3 for TTS
import pyttsx3

# spaCy for simple NLP
import spacy

# Set up Kivy window appearance
Window.clearcolor = (0.9, 0.9, 0.95, 1)
Window.size = (600, 500)
kivy.require("2.0.0")

# Initialize spaCy model (small English model)
nlp = spacy.load("en_core_web_sm")

# Initialize pyttsx3 engine for TTS
engine = pyttsx3.init()
engine.setProperty("rate", 150)

# Initialize Vosk model (make sure you have downloaded and unzipped the model folder)
MODEL_PATH = "model"  # Change this if your folder is named differently
if not os.path.exists(MODEL_PATH):
    raise Exception("Please download the Vosk model and unzip it as 'model' in your working directory.")
vosk_model = Model(MODEL_PATH)

# A helper function for TTS using pyttsx3
def speak_text(text):
    print("Speaking:", text)
    engine.say(text)
    engine.runAndWait()

class VoiceAssistantApp(App):
    def build(self):
        self.root_layout = BoxLayout(orientation="vertical", padding=20, spacing=20)

        self.title_label = Label(
            text="Welcome to Your Offline Voice Assistant",
            font_size=30,
            bold=True,
            color=(0.2, 0.2, 0.2, 1)
        )
        self.root_layout.add_widget(self.title_label)

        self.status_label = Label(
            text="Press the button below to start continuous chat",
            font_size=20,
            color=(0.1, 0.1, 0.1, 1)
        )
        self.root_layout.add_widget(self.status_label)

        self.button = Button(
            text="Start Continuous Chat",
            font_size=22,
            size_hint=(None, None),
            size=(300, 100),
            background_color=(0.3, 0.6, 0.8, 1),
            color=(1, 1, 1, 1)
        )
        self.button.bind(on_press=self.start_listening)
        self.root_layout.add_widget(self.button)

        self.listening = False

        # Initialize PyAudio stream for Vosk
        self.p = pyaudio.PyAudio()
        self.stream = self.p.open(format=pyaudio.paInt16,
                                  channels=1,
                                  rate=16000,
                                  input=True,
                                  frames_per_buffer=8000)
        self.stream.start_stream()

        # Create the recognizer with 16kHz audio
        self.recognizer = KaldiRecognizer(vosk_model, 16000)

        return self.root_layout

    def update_status(self, message):
        self.status_label.text = message

    def process_command(self, text):
        """
        Use spaCy to perform simple NLP. We’ll try to match keywords/entities
        in the input text and return a response.
        """
        doc = nlp(text)
        lower_text = text.lower()
        # Simple keyword based matching (expand as needed)
        if "hello" in lower_text:
            return "Hello, how are you?"
        elif "vanakkam" in lower_text:
            return "vanakkam."
        elif "motivate me" in lower_text:
            return "You can do it! Keep going and believe in yourself."
        elif "sleep" in lower_text:
            return "Getting a good night's sleep is important for your health."
        elif "study tips" in lower_text:
            return "Break your study sessions into chunks, use active recall, and teach what you learn to someone else."
        elif "focus while studying" in lower_text:
            return "Try the Pomodoro technique: Study for 25 minutes, then take a 5-minute break."
        elif "improve memory" in lower_text:
            return "Use mnemonics, practice regularly, and connect new information to what you already know."
        elif "exercise for brain" in lower_text:
            return "Reading, puzzles, and learning new skills can keep your brain sharp."
        elif "fun fact" in lower_text:
            return "Did you know? Honey never spoils! Archaeologists have found pots of honey in ancient tombs that are over 3,000 years old and still edible."
        elif "reduce stress" in lower_text:
            return "Take deep breaths, listen to calming music, or go for a short walk."
        elif "relax my mind" in lower_text:
            return "Try meditation, deep breathing exercises, or journaling to clear your thoughts."
        elif "good habits" in lower_text:
            return "Start small—drink more water, get enough sleep, and stay consistent with your routine."
        elif "drink water" in lower_text:
            return "Staying hydrated improves focus and energy levels. Aim for at least 8 glasses a day."
        elif "importance of sleep" in lower_text:
            return "Sleep is essential for memory, concentration, and overall health. Try to maintain a regular sleep schedule."
        elif "morning routine" in lower_text:
            return "Start your day with stretching, drinking water, and setting goals for the day."
        elif "improve communication skills" in lower_text:
            return "Practice speaking daily, listen to fluent speakers, and read books to expand your vocabulary."
        elif "increase confidence" in lower_text:
            return "Stand tall, make eye contact, and remind yourself of your strengths."
        elif "best way to learn something" in lower_text:
            return "Teach it to someone else! Explaining a concept helps reinforce your understanding."
        elif "how to stay positive" in lower_text:
            return "Focus on what you can control, practice gratitude, and surround yourself with supportive people."
        elif "overcome fear" in lower_text:
            return "Face your fears step by step, stay calm, and remind yourself that growth comes from challenges."
        elif "how to wake up early" in lower_text:
            return "Sleep at a consistent time, avoid screens before bed, and place your alarm across the room."
        elif "benefits of reading" in lower_text:
            return "Reading expands your knowledge, improves focus, and reduces stress."
        elif "time management tips" in lower_text:
            return "Prioritize your tasks, avoid distractions, and use a planner to stay organized."
        elif "best way to learn coding" in lower_text:
            return "Practice daily, work on real projects, and learn from online resources like tutorials and forums."
        elif "improve problem-solving skills" in lower_text:
            return "Break problems into smaller parts, think logically, and practice regularly."
        elif "difference between AI and ML" in lower_text:
            return "AI is the broader concept of machines simulating human intelligence, while ML is a subset that focuses on learning from data."
        elif "what is 5g" in lower_text:
            return "5G is the fifth-generation wireless technology that offers faster speeds, low latency, and greater connectivity."
        elif "what is an antenna" in lower_text:
            return "An antenna is a device that transmits and receives electromagnetic waves for communication."
        elif "who invented the telephone" in lower_text:
            return "Alexander Graham Bell is credited with inventing the telephone in 1876."
        elif "who discovered electricity" in lower_text:
            return "Electricity was studied by many, but Benjamin Franklin’s famous kite experiment in 1752 demonstrated its connection to lightning."
        elif "explain black holes" in lower_text:
            return "Black holes are regions of space where gravity is so strong that nothing, not even light, can escape."
        elif "tell me about satellites" in lower_text:
            return "Satellites are objects in space that orbit planets, used for communication, navigation, and research."
        elif "benefits of meditation" in lower_text:
            return "Meditation reduces stress, improves focus, and enhances emotional well-being."
        elif "best way to stay fit" in lower_text:
            return "Stay active, eat a balanced diet, and maintain a regular exercise routine."
        elif "how to improve digestion" in lower_text:
            return "Eat fiber-rich foods, drink plenty of water, and chew your food thoroughly."
        elif "foods good for brain" in lower_text:
            return "Blueberries, walnuts, dark chocolate, and fatty fish can boost brain health."
        elif "importance of stretching" in lower_text:
            return "Stretching improves flexibility, reduces muscle tension, and prevents injuries."
        elif "immune system" in lower_text:
            return "Eat a nutritious diet, get enough sleep, and stay physically active."
        elif "importance of hydration" in lower_text:
            return "Water keeps your body functioning properly, helps digestion, and boosts energy."
        elif "best time to exercise" in lower_text:
            return "Morning workouts can boost energy, while evening workouts may improve performance."
        elif "improve sleep quality" in lower_text:
            return "Maintain a sleep schedule, limit screen time before bed, and create a relaxing bedtime routine."
        elif "walking important" in lower_text:
            return "Walking improves cardiovascular health, boosts mood, and helps maintain a healthy weight."
        elif "stop" in lower_text:
            return "Goodbye!"
        
        # Example: use spaCy entities if needed:
        for ent in doc.ents:
            if ent.label_ == "PERSON":
                return f"Hello {ent.text}, nice to meet you!"
        return "I didn't understand that."

    def voice_assistant_loop(self):
        self.listening = True
        self.button.text = "Listening... (Say 'stop' to exit)"
        while self.listening:
            self.update_status("Listening...")
            # Vosk recognition loop:
            data = self.stream.read(4000, exception_on_overflow=False)
            if len(data) == 0:
                continue
            if self.recognizer.AcceptWaveform(data):
                result = self.recognizer.Result()
                result_dict = json.loads(result)
                text = result_dict.get("text", "")
                if text:
                    print("Recognized:", text)
                    self.update_status(f"You said: {text}")
                    lower_text = text.lower()
                    if "stop" in lower_text:
                        speak_text("Goodbye!")
                        self.listening = False
                        break
                    response = self.process_command(text)
                    speak_text(response)
        self.button.text = "Start Continuous Chat"
        self.update_status("Chat stopped. Press the button to start again.")

    def start_listening(self, instance):
        if not self.listening:
            Thread(target=self.voice_assistant_loop, daemon=True).start()

    def on_stop(self):
        # Clean up PyAudio stream on app close
        self.stream.stop_stream()
        self.stream.close()
        self.p.terminate()

if __name__ == "__main__":
    VoiceAssistantApp().run()
