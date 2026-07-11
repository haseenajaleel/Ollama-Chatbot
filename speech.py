import speech_recognition as sr
import pyttsx3
import datetime

# 1. Initialize the talking engine
engine = pyttsx3.init()

def speak(text):
    """This function makes the computer speak aloud."""
    print(f"Assistant: {text}")
    engine.say(text)
    engine.runAndWait()

def listen_to_user():
    """This function listens to the microphone and converts voice to text."""
    recognizer = sr.Recognizer()
    
    with sr.Microphone() as source:
        print("\nListening...")
        # Reduce background noise so it hears kids better
        recognizer.adjust_for_ambient_noise(source, duration=0.5)
        audio = recognizer.listen(source)

    try:
        # Convert voice to text using Google's free engine
        user_text = recognizer.recognize_google(audio)
        print(f"You said: {user_text}")
        return user_text.lower()
    except sr.UnknownValueError:
        speak("Sorry, I didn't catch that. Could you repeat it?")
        return ""
    except sr.RequestError:
        speak("My internet connection seems to be down.")
        return ""

# --- THE MAIN LOOP ---
speak("Hello! I am your Python assistant. How can I help you today?")

while True:
    command = listen_to_user()

    # Look for keywords using simple if/elif logic
    if "hello" in command or "hi" in command:
        speak("Well hello there! I hope you are having a fantastic day.")

    elif "time" in command:
        current_time = datetime.datetime.now().strftime("%I:%M %p")
        speak(f"The current time is {current_time}.")

    elif "your name" in command:
        speak("You haven't given me a custom name yet! You can change my code to give me one.")

    elif "joke" in command:
        speak("Why do programmers wear glasses? Because they can't C sharp!")

    elif "stop" in command or "exit" in command or "bye" in command:
        speak("Goodbye! Happy coding!")
        break # This breaks the loop and closes the program