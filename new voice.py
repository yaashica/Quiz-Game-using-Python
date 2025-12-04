import kivy
from kivy.app import App
from kivy.uix.button import Button
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
import os
import playsound
import speech_recognition as sr
from gtts import gTTS
from threading import Thread

kivy.require("2.0.0")  # Ensure Kivy version compatibility

class VoiceAssistantApp(App):
    def build(self):
        layout = BoxLayout(orientation="vertical", padding=20, spacing=10)

        # Title Label
        self.label = Label(text="Press the button to speak", font_size=20)
        layout.add_widget(self.label)

        # Button to activate voice assistant
        self.button = Button(text="Start Voice Assistant", font_size=20, size_hint=(None, None), size=(300, 100))
        self.button.bind(on_press=self.start_listening)
        layout.add_widget(self.button)

        # Listening flag
        self.listening = False

        return layout

    def speak(self, text):
        """Convert text to speech and play the sound."""
        def play_audio():
            tts = gTTS(text=text, lang="en")
            filename = "voice.mp3"
            tts.save(filename)
            playsound.playsound(filename)

        # Run speech in a separate thread to prevent blocking UI
        Thread(target=play_audio).start()

    def get_audio(self):
        """Capture user's voice input and recognize the speech."""
        recognizer = sr.Recognizer()
        with sr.Microphone() as source:
            self.label.text = "Listening..."
            try:
                audio = recognizer.listen(source, timeout=5)  # Timeout added
                self.label.text = "Recognizing..."
                text = recognizer.recognize_google(audio)
                return text
            except sr.UnknownValueError:
                return "Sorry, I couldn't understand that."
            except sr.RequestError:
                return "Network error. Check your connection."
            except Exception as e:
                return f"Error: {str(e)}"

    def process_command(self, text):
        """Process the user's voice command and respond accordingly."""
        text = text.lower()
        self.label.text = f"You said: {text}"

        responses = {
            "hello": "Hello, how are you?",
            "do you remember": "Yes, of course! Your name is Yaashica.",
            "who are you": "I am your voice assistant",
            "weather": "It is a bit sunny today.",
            "motivate me": "You are capable of great things! Stay focused, keep pushing forward, and believe in yourself.",
            "study tips": "Break your study sessions into chunks, use active recall, and teach what you learn to someone else.",
            "focus while studying": "Try the Pomodoro technique: Study for 25 minutes, then take a 5-minute break.",
            "improve memory": "Use mnemonics, practice regularly, and connect new information to what you already know.",
            "exercise for brain": "Reading, puzzles, and learning new skills can keep your brain sharp.",
            "fun fact": "Did you know? Honey never spoils! Archaeologists have found pots of honey in ancient tombs that are over 3,000 years old and still edible.",
            "reduce stress": "Take deep breaths, listen to calming music, or go for a short walk.",
            "how to wake up early": "Sleep at a consistent time, avoid screens before bed, and place your alarm across the room.",
            "best way to learn coding": "Practice daily, work on real projects, and learn from online resources like tutorials and forums.",
            "difference between AI and ML": "AI is the broader concept of machines simulating human intelligence, while ML is a subset that focuses on learning from data.",
            "what is 5G": "5G is the fifth-generation wireless technology that offers faster speeds, low latency, and greater connectivity.",
            "what is an antenna": "An antenna is a device that transmits and receives electromagnetic waves for communication.",
            "who invented the telephone": "Alexander Graham Bell is credited with inventing the telephone in 1876.",
            "who discovered electricity": "Electricity was studied by many, but Benjamin Franklin’s famous kite experiment in 1752 demonstrated its connection to lightning.",
            "explain black holes": "Black holes are regions of space where gravity is so strong that nothing, not even light, can escape.",
            "tell me about satellites": "Satellites are objects in space that orbit planets, used for communication, navigation, and research.",
            "benefits of meditation": "Meditation reduces stress, improves focus, and enhances emotional well-being.",
            "best way to stay fit": "Stay active, eat a balanced diet, and maintain a regular exercise routine.",
            "foods good for brain": "Blueberries, walnuts, dark chocolate, and fatty fish can boost brain health.",
            "importance of hydration": "Water keeps your body functioning properly, helps digestion, and boosts energy.",
            "importance of sleep": "Sleep is essential for memory, concentration, and overall health. Try to maintain a regular sleep schedule."
        }

        if "stop" in text:
            self.speak("Goodbye!")
            self.listening = False
            self.button.text = "Start Voice Assistant"
        elif text in responses:
            self.speak(responses[text])
        else:
            self.speak("I'm not sure how to respond to that.")

    def voice_assistant_loop(self):
        """Continuously listen and respond to voice commands in a separate thread."""
        self.listening = True
        self.button.text = "Listening... (Say 'Stop' to exit)"

        while self.listening:
            text = self.get_audio()
            if text:
                self.process_command(text)

    def start_listening(self, instance):
        """Start the voice assistant in a background thread."""
        if not self.listening:
            Thread(target=self.voice_assistant_loop, daemon=True).start()

if __name__ == "__main__":
    VoiceAssistantApp().run()
