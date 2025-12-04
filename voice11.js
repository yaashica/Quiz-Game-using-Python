// Check for browser support
const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
const recognition = new SpeechRecognition();

const statusDiv = document.getElementById('status');
const startBtn = document.getElementById('startBtn');

// Define a function to speak text using SpeechSynthesis API
function speak(text) {
  const synth = window.speechSynthesis;
  const utterThis = new SpeechSynthesisUtterance(text);
  synth.speak(utterThis);
}

// Process voice commands
function processCommand(text) {
  text = text.toLowerCase();
  statusDiv.textContent = `You said: ${text}`;

  if (text.includes("stop")) {
    speak("Goodbye!");
    recognition.stop();
  } else if (text.includes("hello")) {
    speak("Hello, how are you?");
  } else if (text.includes("do you remember")) {
    speak("Yes, of course! Your name is Yaashica.");
  } else if (text.includes("who are you")) {
    speak("I am your voice assistant.");
  } else if (text.includes("weather")) {
    speak("It is a bit sunny today.");
  } else if (text.includes("motivate me")) {
    speak("You are capable of great things! Stay focused, keep pushing forward, and believe in yourself.");
  }
  // Add additional command checks following the same pattern
  else {
    speak("I didn't understand that.");
  }
}

// Configure recognition settings
recognition.continuous = false;
recognition.interimResults = false;
recognition.lang = 'en-US';

recognition.onstart = () => {
  statusDiv.textContent = "Listening...";
};

recognition.onerror = (event) => {
  statusDiv.textContent = "Error occurred in recognition: " + event.error;
};

recognition.onend = () => {
  startBtn.disabled = false;
  startBtn.textContent = "Start Voice Assistant";
};

recognition.onresult = (event) => {
  const transcript = event.results[0][0].transcript;
  processCommand(transcript);
};

// Button click to start listening
startBtn.addEventListener('click', () => {
  startBtn.disabled = true;
  startBtn.textContent = "Listening... (Say 'Stop' to exit)";
  recognition.start();
});
