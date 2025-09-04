import openai
import pyttsx3
import speech_recognition as sr

# Initialize the OpenAI API key
openai.api_key = 'your-api-key-here'

# Initialize Text-to-Speech Engine
engine = pyttsx3.init()

# Set properties for speech (optional)
engine.setProperty('rate', 150)  # Speed of speech
engine.setProperty('volume', 1)  # Volume (0.0 to 1.0)

# Function to convert text to speech
def speak(text):
    engine.say(text)
    engine.runAndWait()

# Function to listen for voice commands
def listen():
    recognizer = sr.Recognizer()
    mic = sr.Microphone()

    with mic as source:
        print("Listening for a command...")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)
    
    try:
        print("Recognizing...")
        query = recognizer.recognize_google(audio)
        print(f"You said: {query}")
        return query.lower()
    except sr.UnknownValueError:
        print("Sorry, I didn't understand that.")
        return None
    except sr.RequestError:
        print("Could not request results.")
        return None

# Function to interact with OpenAI GPT-3 (ChatGPT)
def chat_with_gpt(prompt):
    response = openai.Completion.create(
        engine="gpt-3.5-turbo",  # Adjust the engine if necessary
        prompt=prompt,
        max_tokens=150,
        temperature=0.7,
    )
    
    answer = response.choices[0].text.strip()
    return answer

# Main function to run the assistant
def run_nova():
    speak("Hello, I am Nova, your assistant. How can I help you today?")
    
    while True:
        query = listen()
        
        if query:
            if 'exit' in query or 'quit' in query:
                speak("Goodbye! Have a great day.")
                break
            else:
                response = chat_with_gpt(query)
                speak(response)
        else:
            speak("Sorry, I didn't catch that. Could you repeat?")

if __name__ == "__main__":
    run_nova()