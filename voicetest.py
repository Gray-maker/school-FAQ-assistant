from voice import VoiceAssistant

assistant = VoiceAssistant()

assistant.speak("Hello Ivy. Your voice assistant is working correctly.")

question = assistant.ask()

if question:
    print("You said:", question)
    assistant.speak("You asked " + question)
else:
    print("No speech detected.")
    assistant.speak("Sorry, I could not understand you.")