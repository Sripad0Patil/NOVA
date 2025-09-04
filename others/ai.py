import speech_recognition as sr
import pyttsx3
import webbrowser

def say(text):
    """Speaks the given text."""
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()

def takecommand():
    """Continuously listens for voice commands."""
    r = sr.Recognizer()
    with sr.Microphone() as source:
        r.adjust_for_ambient_noise(source, duration=1)  # Adjust for background noise
        print("Listening... (Say 'exit' to stop)")
        
        while True:  # Continuous loop
            try:
                audio = r.listen(source, timeout=10, phrase_time_limit=5)
                query = r.recognize_google(audio, language="en-in").lower()
                print(f"User said: {query}")

                if query in ["exit", "stop", "close", "shutdown", "nova close", "nova shutdown"]:
                    say("Goodbye!")
                    break  # Exit the loop
                
                process_command(query)

            except sr.WaitTimeoutError:
                print("Listening timed out. No speech detected.")
                say("No speech detected.")
            except sr.UnknownValueError:
                print("Sorry, I couldn't understand the audio.")
                say("Sorry, I couldn't understand the audio.")
            except sr.RequestError as e:
                print(f"Could not request results. Error: {e}")

def process_command(query):
    """Processes recognized voice commands."""
    if "open youtube" in query:
        say("Opening YouTube")
        webbrowser.open("https://www.youtube.com")
    else:
        say("I didn't understand the command.")

if __name__ == '__main__':
    print("VS Code")
    say("Hello, I am Nova, how can i help you?")
    takecommand()  # Continuous listening
