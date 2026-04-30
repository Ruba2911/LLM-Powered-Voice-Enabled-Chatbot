import os
import subprocess
import speech_recognition as sr
from dotenv import load_dotenv
from elevenlabs.client import ElevenLabs
from groq import Groq

# Load environment variables
load_dotenv()

ELEVEN_API_KEY = os.getenv("ELEVENLABS_API_KEY")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# Initialize Groq AI
client_ai = Groq(api_key=GROQ_API_KEY)

# Initialize ElevenLabs
client_voice = ElevenLabs(api_key=ELEVEN_API_KEY)

recognizer = sr.Recognizer()


def listen():
    with sr.Microphone() as source:
        recognizer.adjust_for_ambient_noise(source)
        print("Listening...")
        audio = recognizer.listen(source)

    try:
        text = recognizer.recognize_google(audio)
        print("You said:", text)
        return text
    except:
        print("Could not understand")
        return ""


def ask_ai(question):

    try:

        response = client_ai.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "user", "content": question}
            ]
        )

        return response.choices[0].message.content

    except Exception as e:
        print("AI Error:", e)
        return "Sorry, I couldn't connect to the AI."


def speak(text):

    print("Assistant:", text)

    audio_stream = client_voice.text_to_speech.convert(
        voice_id="21m00Tcm4TlvDq8ikWAM",
        model_id="eleven_multilingual_v2",
        text=text
    )

    file_path = "voice.mp3"

    with open(file_path, "wb") as f:
        for chunk in audio_stream:
            f.write(chunk)

    subprocess.run([r"C:\Program Files\MPV Player\mpv.exe", file_path])


while True:

    command = listen()

    if command == "":
        continue

    if "stop" in command.lower() or "exit" in command.lower():
        speak("Goodbye!")
        break

    ai_response = ask_ai(command)

    speak(ai_response)