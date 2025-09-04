from groq import Groq
import datetime
from dotenv import load_dotenv
import os
import json

chat_log_path = r"Data\ChatLog.json"

# if not os.path.exists(chat_log_path):
#     with open(chat_log_path, "w") as f:
#         json.dump([], f)  # Write an empty list

# env_vars = dotenv_values(".env")
load_dotenv()

Username = os.getenv("Username")
Assistantname = os.getenv("Assistantname")
GroqAPIKey = os.getenv("GroqAPIKey")

client = Groq(api_key=GroqAPIKey)

messages = []

System = f"""Hello, I am {Username}, You are a very accurate and advanced AI chatbot named {Assistantname} which also has real-time up-to-date information from the internet.
*** Do not tell time until I ask, do not talk too much, just answer the question.***
*** Reply in only English, even if the question is in Hindi, reply in English.***
*** Do not provide notes in the output, just answer the question and never mention your training data. ***
"""

SystemChatBot = [
    {"role": "system", "content": System}
]

try:
    with open(chat_log_path, "r") as f:
        messages = json.load(f)
except FileNotFoundError:
    with open(chat_log_path, "w") as f:
        json.dump([], f)

def RealtimeInformation():
    current_data_time = datetime.datetime.now()
    day = current_data_time.strftime("%A")
    date = current_data_time.strftime("%d")
    month = current_data_time.strftime("%B")
    year = current_data_time.strftime("%Y")
    hour = current_data_time.strftime("%H")
    minute = current_data_time.strftime("%M")
    second = current_data_time.strftime("%S")

    return (f"Please use this real-time information if needed,\n"
            f"Day: {day}\nDate: {date}\nMonth: {month}\nYear: {year}\n"
            f"Time: {hour} hours :{minute} minutes :{second} seconds.\n")


def AnswerModifier(Answer):
    lines = Answer.split('\n')
    non_empty_lines = [line for line in lines if line.strip()]
    modified_answer = '\n'.join(non_empty_lines)
    return modified_answer

def ChatBot (Query):
    """ This function sends the user's query to the chotbot and returns the AI's response."""

    try:
        with open(chat_log_path, "r") as f:
            messages = json.load(f)

        messages.append({"role": "user", "content": f"{Query}"})

        completion = client.chat.completions.create(
            model = "llama3-70b-8192",
            messages=SystemChatBot + [{"role": "system", "content": RealtimeInformation()}] + messages if RealtimeInformation() else [],
            max_tokens = 1024,
            temperature=0.7,
            top_p=1,
            stream=True,
            stop=None
        )

        Answer = ""

        for chunk in completion:
            if chunk.choices[0].delta.content: 
                Answer += chunk.choices[0].delta.content

        Answer = Answer.replace("</s>", "")

        messages.append({"role": "assistant", "content": Answer})

        with open(chat_log_path, "w") as f:
            json.dump(messages, f, indent=4)

        return AnswerModifier(Answer=Answer)
    
    except Exception as e:
        print(f"Error: {e}")
        with open(chat_log_path, "w") as f:
            json.dump([], f, indent=4)
        return ChatBot(Query)
    
if __name__ == "__main__":
    while True:
        user_input = input("Enter Your Question: ")
        print(ChatBot(user_input))
