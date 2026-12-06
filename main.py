from gui import FAQGUI
from grammar import Grammar
from parser import Parser
from responses import ResponseGenerator


def console_mode():
    grammar = Grammar()
    parser = Parser(grammar)
    responder = ResponseGenerator()

    while True:
        question = input("Student > ")

        if question.lower() == "exit":
            break

        category = parser.parse(question)
        response = responder.get_response(category, question)

        print("\nCategory:", category)
        print(response)
        print("-" * 50)


def gui_mode():
    app = FAQGUI()
    app.run()


print("Smart FAQ Assistant")
print("1. GUI")
print("2. Console")

choice = input("Choose mode: ")

if choice == "1":
    gui_mode()
else:
    console_mode()