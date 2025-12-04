import kivy
from kivy.app import App
from kivy.uix.button import Button
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
import os
import time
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
        tts = gTTS(text=text, lang="en")
        filename = "voice.mp3"
        tts.save(filename)
        playsound.playsound(filename)

    def get_audio(self):
        """Capture user's voice input and recognize the speech."""
        recognizer = sr.Recognizer()
        with sr.Microphone() as source:
            self.label.text = "Listening..."
            try:
                audio = recognizer.listen(source)
                self.label.text = "Recognizing..."
                text = recognizer.recognize_google(audio)
                return text
            except sr.UnknownValueError:
                return "Sorry, I couldn't understand that."
            except sr.RequestError:
                return "Network error. Check your connection."

    def voice_assistant_loop(self):
        """Continuously listen and respond to voice commands until user says 'stop'."""
        self.listening = True
        self.button.text = "Listening... (Say 'Stop' to exit)"
        
        while self.listening:
            text = self.get_audio()
            if text:
                self.label.text = f"You said: {text}"
                if "stop" in text.lower():
                    self.speak("Goodbye!")
                    self.listening = False
                    break
                elif "hello" in text.lower():
                    self.speak("Hello, how are you?")
                elif "do you remember" in text.lower():
                    self.speak("Yes, of course! Your name is Yaashica.")
                elif "who are you" in text.lower():
                    self.speak("I am your voice assistant")
                elif "weather" in text.lower():
                    self.speak("It is a bit sunny today.")
                elif " breaks while working" in text.lower():
                    self.speak("Take a 5-10 minute break every hour to stretch and rest your eyes")
                elif "motivate me" in text.lower():
                    self.speak("You are capable of great things! Stay focused, keep pushing forward, and believe in yourself.")
                elif "study tips" in text.lower():
                    self.speak("Break your study sessions into chunks, use active recall, and teach what you learn to someone else.")
                elif "focus while studying" in text.lower():
                    self.speak("Try the Pomodoro technique: Study for 25 minutes, then take a 5-minute break.")
                elif "improve memory" in text.lower():
                    self.speak("Use mnemonics, practice regularly, and connect new information to what you already know.")
                elif "exercise for brain" in text.lower():
                    self.speak("Reading, puzzles, and learning new skills can keep your brain sharp.")
                elif "fun fact" in text.lower():
                    self.speak("Did you know? Honey never spoils! Archaeologists have found pots of honey in ancient tombs that are over 3,000 years old and still edible.")
                elif "reduce stress" in text.lower():
                    self.speak("Take deep breaths, listen to calming music, or go for a short walk.")
                elif "relax my mind" in text.lower():
                    self.speak("Try meditation, deep breathing exercises, or journaling to clear your thoughts.")
                elif "good habits" in text.lower():
                    self.speak("Start small—drink more water, get enough sleep, and stay consistent with your routine.")
                elif "drink water" in text.lower():
                    self.speak("Staying hydrated improves focus and energy levels. Aim for at least 8 glasses a day.")
                elif "importance of sleep" in text.lower():
                    self.speak("Sleep is essential for memory, concentration, and overall health. Try to maintain a regular sleep schedule.")
                elif "morning routine" in text.lower():
                    self.speak("Start your day with stretching, drinking water, and setting goals for the day.")
                elif "improve communication skills" in text.lower():
                    self.speak("Practice speaking daily, listen to fluent speakers, and read books to expand your vocabulary.")
                elif "increase confidence" in text.lower():
                    self.speak("Stand tall, make eye contact, and remind yourself of your strengths.")
                elif "best way to learn something" in text.lower():
                    self.speak("Teach it to someone else! Explaining a concept helps reinforce your understanding.")
                elif "how to stay positive" in text.lower():
                    self.speak("Focus on what you can control, practice gratitude, and surround yourself with supportive people.")
                elif "overcome fear" in text.lower():
                    self.speak("Face your fears step by step, stay calm, and remind yourself that growth comes from challenges.")
                elif "how to wake up early" in text.lower():
                    self.speak("Sleep at a consistent time, avoid screens before bed, and place your alarm across the room.")
                elif "benefits of reading" in text.lower():
                    self.speak("Reading expands your knowledge, improves focus, and reduces stress.")
                elif "time management tips" in text.lower():
                    self.speak("Prioritize your tasks, avoid distractions, and use a planner to stay organized.")
                elif "best way to learn coding" in text.lower():
                    self.speak("Practice daily, work on real projects, and learn from online resources like tutorials and forums.")
                elif "improve problem-solving skills" in text.lower():
                    self.speak("Break problems into smaller parts, think logically, and practice regularly.")
                elif "difference between AI and ML" in text.lower():
                    self.speak("AI is the broader concept of machines simulating human intelligence, while ML is a subset that focuses on learning from data.")
                elif "what is 5G" in text.lower():
                    self.speak("5G is the fifth-generation wireless technology that offers faster speeds, low latency, and greater connectivity.")
                elif "what is an antenna" in text.lower():
                    self.speak("An antenna is a device that transmits and receives electromagnetic waves for communication.")
                elif "who invented the telephone" in text.lower():
                    self.speak("Alexander Graham Bell is credited with inventing the telephone in 1876.")
                elif "who discovered electricity" in text.lower():
                    self.speak("Electricity was studied by many, but Benjamin Franklin’s famous kite experiment in 1752 demonstrated its connection to lightning.")
                elif "explain black holes" in text.lower():
                    self.speak("Black holes are regions of space where gravity is so strong that nothing, not even light, can escape.")
                elif "tell me about satellites" in text.lower():
                    self.speak("Satellites are objects in space that orbit planets, used for communication, navigation, and research.")
                elif "simple exercises" in text.lower():
                    self.speak("Neck rolls, shoulder shrugs, and seated leg lifts are great desk exercises")
                elif "reduce eye strain " in text.lower():
                    self.speak("Follow the 20-20-20 rule: Every 20 minutes, look at something 20 feet away for 20 seconds")
                elif " ideal sitting posture" in text.lower():
                    self.speak("Sit with your back straight, feet flat on the floor, and your screen at eye level")
                elif "How much sleep" in text.lower():
                    self.speak("Adults need about 7-9 hours of sleep each night for optimal health.")
                elif "healthy food" in text.lower():
                    self.speak("Try nuts, fruits, or yogurt — they're nutritious and energizing")
                elif "boost my energy " in text.lower():
                    self.speak("Stay hydrated, eat balanced meals, move regularly, and get enough sleep")
                elif "signs of poor posture" in text.lower():
                    self.speak("Common signs include back pain, neck strain, rounded shoulders, and frequent headaches")
                elif "energy-boosting tips" in text.lower():
                    self.speak("Drink water, stretch, step outside for fresh air, or have a healthy snack")
                elif "avoid back pain" in text.lower():
                    self.speak("Use a chair with lumbar support, sit upright, and take regular standing breaks")
                if "benefits of meditation" in text.lower():
                    self.speak("Meditation reduces stress, improves focus, and enhances emotional well-being.")
                elif "best way to stay fit" in text.lower():
                    self.speak("Stay active, eat a balanced diet, and maintain a regular exercise routine.")
                elif "how to improve digestion" in text.lower():
                    self.speak("Eat fiber-rich foods, drink plenty of water, and chew your food thoroughly.")
                elif "foods good for brain" in text.lower():
                    self.speak("Blueberries, walnuts, dark chocolate, and fatty fish can boost brain health.")
                elif "importance of stretching" in text.lower():
                    self.speak("Stretching improves flexibility, reduces muscle tension, and prevents injuries.")
                elif "immune system" in text.lower():
                    self.speak("Eat a nutritious diet, get enough sleep, and stay physically active.")
                elif "importance of hydration" in text.lower():
                    self.speak("Water keeps your body functioning properly, helps digestion, and boosts energy.")
                elif "ways to reduce belly fat" in text.lower():
                    self.speak("Eat a high-protein diet, avoid sugary drinks, and exercise regularly.")
                elif "benefits of yoga" in text.lower():
                    self.speak("Yoga enhances flexibility, reduces stress, and improves overall well-being.")
                elif "foods to avoid for better health" in text.lower():
                    self.speak("Limit processed foods, sugary drinks, and excessive salt for better health.")
                elif "how to maintain healthy skin" in text.lower():
                    self.speak("Stay hydrated, use sunscreen, and eat antioxidant-rich foods.")
                elif "best time to exercise" in text.lower():
                    self.speak("Morning workouts can boost energy, while evening workouts may improve performance.")
                elif "improve sleep quality" in text.lower():
                    self.speak("Maintain a sleep schedule, limit screen time before bed, and create a relaxing bedtime routine.")
                elif "what are superfoods" in text.lower():
                    self.speak("Superfoods like spinach, berries, and nuts are packed with nutrients that benefit health.")
                elif "walking important" in text.lower():
                    self.speak("Walking improves cardiovascular health, boosts mood, and helps maintain a healthy weight.")
                elif "importance of deep breathing" in text.lower():
                    self.speak("Deep breathing reduces stress, improves oxygen flow, and enhances relaxation.")
                elif "how to strengthen bones" in text.lower():
                    self.speak("Eat calcium-rich foods, get enough vitamin D, and do weight-bearing exercises.")
                elif "tips for a strong heart" in text.lower():
                    self.speak("Exercise regularly, eat heart-healthy foods, and manage stress effectively.")
                elif "natural ways to relieve pain" in text.lower():
                    self.speak("Try hot or cold therapy, practice relaxation techniques, or do gentle stretching.")
                elif "benefits of probiotics" in text.lower():
                    self.speak("Probiotics support gut health, boost immunity, and aid digestion.")
                elif "how to maintain healthy blood pressure" in text.lower():
                    self.speak("Reduce sodium intake, exercise regularly, and manage stress levels.")
                elif "importance of morning sunlight" in text.lower():
                    self.speak("Morning sunlight helps regulate your body clock, boosts vitamin D, and enhances mood.")
                elif "how to detox naturally" in text.lower():
                    self.speak("Drink plenty of water, eat fiber-rich foods, and reduce processed food intake.")
                elif "why is protein important" in text.lower():
                    self.speak("Protein is essential for muscle repair, energy, and overall body function.")
                elif "how to balance hormones naturally" in text.lower():
                    self.speak("Eat nutrient-dense foods, manage stress, and get enough sleep.")
                elif "how to relieve headaches naturally" in text.lower():
                    self.speak("Drink water, rest in a dark room, or try a cold compress on your forehead.")
                elif "improve eyesight" in text.lower():
                    self.speak("Eat foods rich in vitamin A, take breaks from screens, and do eye exercises.")
                else:
                    self.speak("I didn't understand that.")

        self.button.text = "Start Voice Assistant"

    def start_listening(self, instance):
        """Start the voice assistant in a separate thread."""
        if not self.listening:
            Thread(target=self.voice_assistant_loop, daemon=True).start()

# Run the Kivy App
if __name__ == "__main__":
    VoiceAssistantApp().run()