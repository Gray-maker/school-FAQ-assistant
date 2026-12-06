class Parser:

    def __init__(self, grammar):

        self.grammar = grammar

        self.categories = {

            "School Information and Programmes": [

                "school",
                "programme",
                "program",
                "computer",
                "information",
                "technology",
                "admission",
                "requirements",
                "located",
                "location",
                "dean",
                "contact"

            ],

            "Course Registration": [

                "register",
                "registration",
                "course",
                "courses",
                "unit",
                "units",
                "portal",
                "drop",
                "add"

            ],

            "Fees and Finance": [

                "fee",
                "fees",
                "payment",
                "pay",
                "receipt",
                "statement",
                "balance",
                "finance",
                "arrears"

            ],

            "Examinations and Academic Progress": [

                "exam",
                "examination",
                "cat",
                "supplementary",
                "retake",
                "probation",
                "repeat",
                "results",
                "academic",
                "discontinued"

            ],

            "Deferment and Readmission": [

                "defer",
                "deferment",
                "readmission",
                "readmit"

            ],

            "Internal and External Attachment": [

                "attachment",
                "internal",
                "external",
                "internship",
                "placement",
                "letter"

            ],

            "Final Year Project": [

                "project",
                "proposal",
                "presentation",
                "supervisor"

            ],

            "Graduation and Clearance": [

                "graduation",
                "graduate",
                "clearance",
                "certificate",
                "transcript"

            ],

            "General Questions": [

                 "advisor",
                  "academic",
                 "recommendation",
                 "letter",
                 "technical",
                 "issue",
                 "issues",
                 "ict",
                 "support",
                 "help",
                 "attachment",
                 "report",
                 "supervisor",
                 "dean",
                 "office",
                 "appointment",
                 "meeting"

            ]

        }

    def tokenize(self, sentence):

        sentence = sentence.lower()

        for char in "?.,!;:":
            sentence = sentence.replace(char, "")

        return sentence.split()

    def parse(self, sentence):

        tokens = self.tokenize(sentence)

        scores = {}

        for category, keywords in self.categories.items():

            score = 0

            for token in tokens:

                if token in keywords:
                    score += 1

            scores[category] = score

        best_category = max(scores, key=scores.get)

        if scores[best_category] == 0:
            return "Unknown"

        return best_category

    def display_categories(self):

        print("\nSupported Categories\n")

        for category in self.categories:
            print("-", category)