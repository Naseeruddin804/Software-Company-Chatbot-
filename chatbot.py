import json
import speech_recognition as sr
import pyttsx3


with open("faq.json", "r") as file:
    faq_data = json.load(file)


engine = pyttsx3.init()

def speak(text):
    print("Chatbot:", text)
    engine.say(text)
    engine.runAndWait()

def listen():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("🎤 Listening...")
        audio = recognizer.listen(source)
        try:
            text = recognizer.recognize_google(audio)
            print("You (voice):", text)
            return text.lower()
        except sr.UnknownValueError:
            return ""
        except sr.RequestError:
            return ""

def find_answer(user_input):
    greetings = ["hi", "hello", "hey"]
    polite_words = ["thank you", "thanks", "bye"]

    if any(greet in user_input for greet in greetings):
        return "Hello! How can I help you?"

    if any(word in user_input for word in polite_words):
        return "You're welcome! Have a nice day."

    for keyword, answer in faq_data.items():
        if all(word in user_input for word in keyword.split()):
            return answer

    if "solution" in user_input or "need" in user_input:
        return "Do you need a mobile, web, or desktop solution?"
    
    if "business" in user_input:
        return "Can you tell me more about your business type?"

    return "Sorry, I didn’t understand that. Please repeat."


print(" Welcome to the Voice + Text Chatbot!")
mode = input("Type 'voice' to speak or 'text' to type: ").strip().lower()


while True:
    if mode == "voice":
        user_input = listen()
    else:
        user_input = input("You (text): ").strip().lower()

    if user_input in ["exit", "quit", "bye"]:
        speak("Thank you for visiting. Goodbye!")
        break

    if user_input == "":
        speak("Sorry, I didn’t catch that. Please try again.")
        continue

    response = find_answer(user_input)
    speak(response)
