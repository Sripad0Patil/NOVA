from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from dotenv import load_dotenv
import os
import mtranslate as mt
import time
import selenium.common.exceptions
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import ssl
import certifi

ssl_context = ssl.create_default_context(cafile=certifi.where())



chat_log_path = r"Data\Voice.html"

load_dotenv()

InputLanguage = os.getenv("InputLanguage")

HtmlCode = '''<!DOCTYPE html>
<html lang="en">
<head>
    <title>Speech Recognition</title>
</head>
<body>
    <button id="start" onclick="startRecognition()">Start Recognition</button>
    <button id="end" onclick="stopRecognition()">Stop Recognition</button>
    <p id="output"></p>

    <script>
        const output = document.getElementById('output');
        let recognition;
        let isRecognizing = false; // Flag to track recognition state

        function startRecognition() {
            if (isRecognizing) return; // Prevent multiple instances
            
            recognition = new (window.SpeechRecognition || window.webkitSpeechRecognition)();
            recognition.lang = 'en-US';
            recognition.continuous = true;
            
            recognition.onresult = function(event) {
                const transcript = event.results[event.results.length - 1][0].transcript;
                output.textContent += transcript + " "; // Add space for readability
            };

            recognition.onend = function() {
                if (isRecognizing) recognition.start(); // Only restart if still recognizing
            };

            isRecognizing = true; // Set flag
            recognition.start();
        }

        function stopRecognition() {
            if (!isRecognizing) return; // If not recognizing, do nothing
            
            isRecognizing = false; // Update flag to prevent restart
            recognition.onend = null; // Remove auto-restart behavior
            recognition.stop();
            output.innerHTML = "";
        }
    </script>
</body>
</html>
'''

HtmlCode = str(HtmlCode).replace("recongnition = '';", f"recongnition.lang = '{InputLanguage}';")

with open(chat_log_path, "w") as f:
    f.write(HtmlCode)

current_dir = os.getcwd()
Link = f"{current_dir}/Data/Voice.html"

chrome_optoins = Options()
# chrome_optoins.add_argument("--ignore-certificate-errors")
# chrome_optoins.add_argument("--disable-web-security")
# chrome_optoins.add_argument("--allow-running-insecure-content")
user_agent ='Mozilla/5.0 (Windows NT 11.0; Win64; x64) AppleWebkit/537.36 (KHTML, like Gecko) Chrome/100.0.4896.75 Safari/537.36'

chrome_optoins.add_argument(f'user-agent={user_agent}')
chrome_optoins.add_argument("--use-fake-ui-for-media-stream")
chrome_optoins.add_argument("--use-fake-device-for-media-stream")
chrome_optoins.add_argument("--headless-new")
chrome_optoins.add_argument("--ignore-certificate-errors")
chrome_optoins.add_argument("--allow-running-insecure-content")



service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service, options=chrome_optoins)

TempDirPath= rf"{current_dir}/Frontend/Files"

def SetAssistantStatus(Status):
    with open(rf'{TempDirPath}/Status.data', "w", encoding='utf-8') as file:
        file.write(Status)

def QueryModifier(Query):
    new_query = Query.lower().strip()
    query_words = new_query.split()
    question_words = ["how", "who", "what", "why", "when", "where", "which", "whose", "whom", "can you", "what's", "where's", "how's", "could you"]
    
    if any(word + " " in new_query for word in query_words):
        if query_words[-1][-1] in ['.', '?', '!']:
            new_query = new_query[:-1] + "?"
        else:
            new_query += "?"
    else:
        if query_words[-1][-1] in ['.', '?', '!']:
            new_query = new_query[:-1] + "."
        else:
            new_query += "."

    return new_query.capitalize()

def UniversalTranslater(Text):
    english_translation = mt.translate(Text, "en", "auto")
    return english_translation.capitalize()

def SpeechRecognition():
    driver.get("file:///" + Link)
    driver.find_element(by=By.ID, value="start").click()

    while True:
        try:
            Text = driver.find_element(by=By.ID, value="output").text

            if Text:
                driver.find_element(by=By.ID, value="end").click()

                if InputLanguage.lower() == "en" or "en" in InputLanguage.lower():
                    return QueryModifier(Text)
                else:
                    SetAssistantStatus("Translating....")
                    return QueryModifier(UniversalTranslater(Text))
                
        except Exception as e:
            pass

if __name__ == "__main__":
    while True:
        Text = SpeechRecognition()
        print(Text)