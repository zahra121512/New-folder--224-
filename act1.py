import speech_recognition as sr
import pyttsx3

def say(text):
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()

def see():
    recognizer = sr.Recognizer()
    try:
        with sr.Microphone() as source:
            print("Please speak now...")
            audio = recognizer.listen(source, phrase_time_limit=10)
        try:
            text = recognizer.recognize_google(audio)
            print("You said:", text)
            return text
        except sr.UnknownValueError:
            print("Sorry, about that i could not understand what you said")
            return ""
        except sr.RequestError:
            print("Sorry, there was an error with the speech recognition service.")
            return ""
    except OSError:
        print("No microphone found. Please connect a microphone and try again.")
        return ""
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        return ""

if __name__ == "__main__":
    print("Say something and I'll repeat it back to you.")
    spoken_text = see()
    if spoken_text:
        say("You said: " + spoken_text)