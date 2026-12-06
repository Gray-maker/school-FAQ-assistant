# Smart Grammar-Based FAQ Assistant

## Overview

The Smart Grammar-Based FAQ Assistant is a Python-based application developed for the School of Computer Science and Information Technology.

The assistant uses a Context-Free Grammar (CFG) parser to classify student queries and generate appropriate responses.

The system supports:

- Text-based interaction
- Voice input
- Voice output
- WhatsApp integration
- Grammar-based query classification

---

## Features

- Grammar-based parser
- JSON knowledge base
- Voice Recognition
- Text-to-Speech
- GUI using Tkinter
- WhatsApp support

---

## Project Structure

```
FAQ/
│
├── main.py
├── grammar.py
├── parser.py
├── responses.py
├── voice.py
├── gui.py
├── whatsapp.py
├── dataset.json
├── requirements.txt
└── README.md
```

---

## Installation

Create a virtual environment.

Install dependencies.

```
pip install -r requirements.txt
```

---

## Running the GUI

```
python gui.py
```

---

## Running WhatsApp

```
python whatsapp.py
```

---

## Running Voice

```
python voice.py
```

---

## Technologies Used

- Python
- Tkinter
- JSON
- NLTK
- SpeechRecognition
- PyAudio
- pyttsx3
- PyWhatKit

---

## Assignment Requirements Covered

✔ Dataset containing more than 40 student queries

✔ Context-Free Grammar (CFG)

✔ Grammar Parser

✔ Simulated Office Responses

✔ Voice Interface

✔ Text Interface

✔ WhatsApp Integration

✔ Grammar Refactoring

✔ AI-supported Voice Processing

## Grammar Evaluation

The grammar was refined to minimize ambiguity by grouping similar sentence structures into common production rules.

Left recursion was avoided to improve parser performance.

Redundant grammar rules were removed to improve maintainability.

The parser was tested using representative student queries from all supported categories.

## AI Validation

Artificial Intelligence tools were used during the development of the project to assist with grammar construction, dataset preparation, and natural language refinement.

All generated responses were manually reviewed and validated by the student before inclusion in the final system to ensure accuracy and contextual relevance.

---

## Author

School of Computer Science and Information Technology

Grammar-Based FAQ Assistant Project