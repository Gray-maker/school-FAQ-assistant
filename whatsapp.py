import parser
import pywhatkit as kit
import time

from parser import Parser
from grammar import Grammar
from responses import ResponseGenerator


class WhatsAppAssistant:

    def __init__(self):

        self.grammar = Grammar()
        self.parser = Parser(self.grammar)
        self.responses = ResponseGenerator()

    def process_query(self, question):

        category = self.parser.parse(question)

        response = self.responses.get_response(category, question)

        return category, response

    def send_message(self, phone_number, question):

        category, response = self.process_query(question)

        message = (
            "Smart FAQ Assistant\n\n"
            f"Category: {category}\n\n"
            f"{response}"
        )

        hour = time.localtime().tm_hour
        minute = time.localtime().tm_min + 2

        if minute >= 60:
            hour += 1
            minute -= 60

        kit.sendwhatmsg(
            phone_number,
            message,
            hour,
            minute,
            wait_time=15,
            tab_close=True,
            close_time=5
        )

        print("Message scheduled successfully.")


if __name__ == "__main__":

    assistant = WhatsAppAssistant()

    phone = input("Enter WhatsApp Number (e.g. +2547XXXXXXXX): ")

    question = input("Enter Student Question: ")

    assistant.send_message(phone, question)