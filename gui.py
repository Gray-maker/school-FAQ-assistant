import json
import tkinter as tk
from tkinter import messagebox
from tkinter import simpledialog

from parser import Parser
from responses import ResponseGenerator
from voice import VoiceAssistant
from grammar import Grammar
from whatsapp import WhatsAppAssistant

class FAQGUI:

    def __init__(self):

        self.grammar = Grammar()
        self.parser = Parser(self.grammar)
        self.responses = ResponseGenerator()
        self.voice = VoiceAssistant()
        with open("dataset.json", "r") as file:
            self.config = json.load(file)
        self.whatsapp = WhatsAppAssistant()
        self.root = tk.Tk()
        self.root.configure(bg="#1e1e1e")
        self.root.title("Smart FAQ Assistant")
        self.root.geometry("700x600")

        title = tk.Label(
            self.root,
            text="Smart FAQ Assistant\nSchool of Computer Science and Information Technology",
            font=("Arial", 16, "bold"),
            bg="#1e1e1e",
            fg="white"
        )
        title.pack(pady=10)

        tk.Label(
            self.root,
            text="Conversation",
            font=("Arial", 12, "bold"),
            bg="#1e1e1e",
            fg="white"
        ).pack()

        
        # Chat display frame
        chat_frame = tk.Frame(self.root)
        chat_frame.pack(pady=10)

        scrollbar = tk.Scrollbar(chat_frame)

        self.chat = tk.Text(
            chat_frame,
            width=80,
            height=22,
            wrap="word",
            bg="#2b2b2b",
            fg="white",
            insertbackground="white",
            yscrollcommand=scrollbar.set
        )

        scrollbar.config(command=self.chat.yview)

        scrollbar.pack(side="right", fill="y")
        self.chat.pack(side="left")

        self.chat.tag_config(
            "student",
            foreground="#4FC3F7",
            font=("Arial", 10, "bold")
        )

        self.chat.tag_config(
            "assistant",
            foreground="#81C784",
            font=("Arial", 10, "bold")
        )

        self.chat.tag_config(
            "category",
            foreground="#FFD54F",
            font=("Arial", 10, "bold")
        )

        # Initial assistant message
        self.chat.insert(
            tk.END,
            "\n--------------------------------------------\n"
        )
        self.chat.insert(
            tk.END,
            "🤖 Assistant\n",
            "assistant"
        )
        self.chat.insert(
            tk.END,
            "Welcome! Ask me any question about the School of Computer Science and Information Technology.\n\n"
        )

        tk.Label(
            self.root,
            text="Enter your question:",
            bg="#1e1e1e",
            fg="white"
        ).pack()

        self.entry = tk.Entry(
            self.root,
            width=80
        )

        self.entry.pack(pady=5)

        self.entry.bind("<Return>", self.send_question)

        button_frame = tk.Frame(self.root)
        button_frame.pack(pady=10)

        tk.Button(
            button_frame,
            text="Send",
            width=12,
            command=self.send_question
        ).grid(row=0, column=0, padx=5)

        tk.Button(
            button_frame,
            text="Voice",
            width=12,
            command=self.voice_question
        ).grid(row=0, column=1, padx=5)

        tk.Button(
            button_frame,
            text="Clear",
            width=12,
            command=self.clear_chat
        ).grid(row=0, column=2, padx=5)
        tk.Button(
            button_frame,
          text="WhatsApp",
          width=12,
         command=self.send_whatsapp
        )         .grid(row=0, column=4, padx=5)

        tk.Button(
            button_frame,
            text="Exit",
            width=12,
            command=self.root.destroy
        ).grid(row=0, column=3, padx=5)

        self.voice_enabled = tk.BooleanVar(value=True)

        tk.Checkbutton(
            self.root,
            text="Read responses aloud",
            variable=self.voice_enabled,
            bg="#1e1e1e",
            fg="white",
            selectcolor="#2b2b2b"
        ).pack()

        self.status = tk.Label(
            self.root,
            text="Ready",
            bg="#1e1e1e",
            fg="white",
            bd=1,
            relief=tk.SUNKEN,
            anchor="w"
        )

        self.status.pack(fill=tk.X, side=tk.BOTTOM)

    def send_question(self, event=None):

        question = self.entry.get().strip()

        if question == "":
            return
        
        self.status.config(text="Processing...")

        category = self.parser.parse(question)

        response = self.responses.get_response(category, question)

        self.chat.insert(
            tk.END,
            "\n--------------------------------------------\n"
        )

        self.chat.insert(
            tk.END,
            "👤 Student\n",
            "student"
        )

        self.chat.insert(
            tk.END,
            question + "\n\n"
        )

        self.chat.insert(
            tk.END,
            f"📂 Category: {category}\n\n",
            "category"
        )

        self.chat.insert(
            tk.END,
            "🤖 Assistant\n",
            "assistant"
        )

        self.chat.insert(
            tk.END,
            response + "\n\n"
        )
        self.chat.see(tk.END)
        self.status.config(text="Ready")

        if self.voice_enabled.get():
            self.voice.speak(response)

        self.entry.delete(0, tk.END)

    def voice_question(self):

        question = self.voice.ask()

        if question:

            self.entry.delete(0, tk.END)

            self.entry.insert(0, question)

            self.send_question()

        else:

            messagebox.showinfo(
                "Voice",
                "Sorry, I could not understand your speech."
            )
            
    def send_whatsapp(self):

        question = self.entry.get().strip()

        if question == "":
            messagebox.showwarning(
                "No Question",
                "Please enter a question first."
            )
            return

        phone = simpledialog.askstring(
            "WhatsApp",
            "Enter phone number (e.g. +2547XXXXXXXX):"
        )

        if phone:

            self.whatsapp.send_message(phone, question)

            messagebox.showinfo(
                "WhatsApp",
                "Message scheduled successfully."
            )

    def clear_chat(self):

        self.chat.delete(1.0, tk.END)

        self.chat.insert(
            tk.END,
            "🤖 Assistant\n",
            "assistant"
        )
        self.chat.insert(
            tk.END,
            "Welcome! Ask me any question about the School of Computer Science and Information Technology.\n\n"
        )

    def run(self):

        self.root.mainloop()


if __name__ == "__main__":

    app = FAQGUI()

    app.run()