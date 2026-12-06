import speech_recognition as sr
import pyttsx3


class VoiceAssistant:

    def __init__(self):

        self.engine = pyttsx3.init()

        self.engine.setProperty("rate", 165)

        self.engine.setProperty("volume", 1.0)

        voices = self.engine.getProperty("voices")

        if len(voices) > 1:
            self.engine.setProperty(
                "voice",
                voices[1].id
            )

        self.recognizer = sr.Recognizer()

    # ---------------------------------------------

    def speak(self, text):
        """
        Converts text into speech.
        """

        try:

            self.engine.say(text)

            self.engine.runAndWait()

        except Exception as e:

            print("Speech Error:", e)

    # ---------------------------------------------

    def listen(self):
        """
        Listen through microphone
        and convert speech into text.
        """

        with sr.Microphone() as source:

            print("\nListening...")

            self.recognizer.adjust_for_ambient_noise(
                source,
                duration=1
            )

            audio = self.recognizer.listen(
                source,
                timeout=7,
                phrase_time_limit=10
            )

        try:

            print("Recognizing...")

            text = self.recognizer.recognize_google(audio)

            print("You said:", text)

            return text

        except sr.UnknownValueError:

            return None

        except sr.RequestError:

            return None

    # ---------------------------------------------

    def ask(self):

        self.speak("Please ask your question.")

        return self.listen()


# ---------------------------------------------
# Testing
# ---------------------------------------------

if __name__ == "__main__":

    assistant = VoiceAssistant()

    question = assistant.ask()

    if question:

        print(question)

        assistant.speak(
            "You asked " + question
        )

    else:

        assistant.speak(
            "Sorry. I did not understand you."
        )