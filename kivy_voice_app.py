# kivy_voice_app.py
import kivy
from kivy.app import App
from kivy.uix.button import Button
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from threading import Thread
from voice_assistant import voice_assistant_loop, stop_voice_assistant

kivy.require("2.0.0")  # Ensure Kivy version compatibility

class VoiceAssistantApp(App):
    def build(self):
        layout = BoxLayout(orientation="vertical", padding=20, spacing=10)

        self.label = Label(text="Press the button to speak", font_size=20)
        layout.add_widget(self.label)

        self.button = Button(text="Start Voice Assistant", font_size=20, size_hint=(None, None), size=(300, 100))
        self.button.bind(on_press=self.start_listening)
        layout.add_widget(self.button)

        self.listening = False
        return layout

    def start_listening(self, instance):
        if not self.listening:
            self.listening = True
            Thread(target=voice_assistant_loop, daemon=True).start()

if __name__ == "__main__":
    VoiceAssistantApp().run()





        


