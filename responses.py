import json
import difflib


class ResponseGenerator:
    def __init__(self, dataset_file="dataset.json"):
        """
        Load all FAQ data from the JSON file.
        """

        try:
            with open(dataset_file, "r", encoding="utf-8") as file:
                self.data = json.load(file)

        except FileNotFoundError:
            print("ERROR: dataset.json not found.")
            self.data = []

        # Default responses when no exact question is matched
        self.default_responses = {

            "School Information and Programmes":
                "Please contact the School Office for further information regarding programmes and admission.",

            "Course Registration":
                "Please visit the Student Portal or contact your Department for assistance with course registration.",

            "Fees and Finance":
                "Please contact the Finance Office regarding fee-related enquiries.",

            "Examinations and Academic Progress":
                "Please consult your Department or the Examination Office regarding examination matters.",

            "Deferment and Readmission":
                "Please submit your application through the appropriate university office for consideration.",

            "Internal and External Attachment":
                "Please contact the Attachment Coordinator for further guidance.",

            "Final Year Project":
                "Please consult your Project Coordinator or assigned supervisor.",

            "Graduation and Clearance":
                "Please visit the Registrar (Academic Affairs) regarding graduation matters.",

            "General Questions":
                "Please contact the School Office or ICT Support for further assistance.",

            "Unknown":
                "Sorry, I could not understand your question. Please rephrase and try again."
        }

    def get_response(self, category, user_question):
        """
        Returns the best matching answer.
        """

        if not self.data:
            return self.default_responses["Unknown"]

        user_question = user_question.lower().strip()

        # ------------------------------------------------
        # 1. Exact Match
        # ------------------------------------------------

        for item in self.data:

            if item["question"].lower() == user_question:

                return item["response"]

        # ------------------------------------------------
        # 2. Close Match
        # ------------------------------------------------

        all_questions = [
            item["question"] for item in self.data
        ]

        match = difflib.get_close_matches(
            user_question,
            all_questions,
            n=1,
            cutoff=0.60
        )

        if match:

            for item in self.data:

                if item["question"] == match[0]:

                    return item["response"]

        # ------------------------------------------------
        # 3. Category Match
        # ------------------------------------------------

        return self.default_responses.get(
            category,
            self.default_responses["Unknown"]
        )

    def get_all_questions(self):
        """
        Returns every stored FAQ.
        """

        return [item["question"] for item in self.data]

    def search_keyword(self, keyword):
        """
        Search FAQs using keywords.
        """

        keyword = keyword.lower()

        results = []

        for item in self.data:

            for word in item["keywords"]:

                if keyword in word.lower():

                    results.append(item)

                    break

        return results