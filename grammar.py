"""
grammar.py

Contains the Context-Free Grammar
used to model student questions.
"""


class Grammar:

    def __init__(self):

        self.rules = {

            "QUESTION": [

                ["WH", "VERB", "OBJECT"],

                ["AUX", "SUBJECT", "VERB", "OBJECT"],

                ["WH", "AUX", "SUBJECT", "VERB", "OBJECT"],

                ["WH", "OBJECT"]

            ],

            "WH": [

                "how",

                "what",

                "when",

                "where",

                "who",

                "why"

            ],

            "AUX": [

                "can",

                "do",

                "does",

                "is",

                "are"

            ],

            "SUBJECT": [

                "i",

                "student",

                "students"

            ],

            "VERB": [

                "register",

                "apply",

                "download",

                "collect",

                "pay",

                "check",

                "change",

                "appeal",

                "defer",

                "repeat",

                "contact",

                "obtain",

                "choose",

                "submit",

                "qualify",

                "begin"

                "request",
                "report",
                "meet",
                "find",
                "visit",
                "schedule",

            ],

            "OBJECT": [

                "courses",

                "registration",

                "fees",

                "fee",

                "statement",

                "receipt",

                "balance",

                "exam",

                "cat",

                "supplementary",

                "retake",

                "graduation",

                "clearance",

                "transcript",

                "certificate",

                "attachment",

                "project",

                "supervisor",

                "proposal",

                "dean",

                "school",

                "programme",
                "advisor",
                "recommendation",
                "letter",
                "support",
                "issue",
                "issues",
                "office",
                "report",
                "supervisor",
                "meeting",

            ]

        }

    def get_rules(self):
        return self.rules

    def display(self):

        print("\nContext-Free Grammar\n")

        for lhs, rhs in self.rules.items():
            print(lhs, "->", rhs)