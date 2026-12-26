
import random
import re
import unicodedata


class AlexBrain:
    def __init__(self):
        self.name = "ALEX AI"
        self.version = "0.1"

        self.responses = {
            "greeting": {
                "ht": [
                    "Bonjou! Kijan mwen ka ede w?",
                    "Alo! Mwen kontan pale avèk ou.",
                    "Byenveni! Mwen se ALEX AI."
                ],
                "fr": [
                    "Bonjour ! Comment puis-je vous aider ?",
                    "Salut ! Ravi de discuter avec vous."
                ],
                "en": [
                    "Hello! How can I help you?",
                    "Hi! Nice to meet you."
                ]
            },
            "identity": {
                "ht": [
                    "Mwen rele ALEX AI. Mwen se yon asistan lokal ki nan devlopman."
                ],
                "fr": [
                    "Je m'appelle ALEX AI. Je suis un assistant local en développement."
                ],
                "en": [
                    "My name is ALEX AI. I am a local assistant under development."
                ]
            },
            "thanks": {
                "ht": ["Se plezi mwen!"],
                "fr": ["Avec plaisir !"],
                "en": ["You're welcome!"]
            },
            "help": {
                "ht": [
                    "Mwen kapab salye ou, prezante tèt mwen, "
                    "reponn kèk kesyon debaz epi kenbe memwa lokal."
                ],
                "fr": [
                    "Je peux vous saluer, me présenter et répondre "
                    "à quelques questions simples."
                ],
                "en": [
                    "I can greet you, introduce myself and answer "
                    "some basic questions."
                ]
            }
        }

        self.patterns = {
            "greeting": [
                "bonjou", "bonswa", "alo", "salut",
                "hello", "hi", "good morning",
                "bonjour", "bonsoir", "coucou"
            ],
            "identity": [
                "ki moun ou ye", "kijan ou rele",
                "koman ou rele", "who are you",
                "what is your name", "comment tu t'appelles",
                "qui es tu"
            ],
            "thanks": [
                "mesi", "mèsi", "merci", "thanks",
                "thank you", "gracias"
            ],
            "help": [
                "ede mwen", "help", "aide moi",
                "que peux tu faire", "kisa ou ka fe",
                "what can you do"
            ]
        }

    def normalize(self, text):
        text = text.lower().strip()
        text = unicodedata.normalize("NFC", text)
        text = re.sub(r"[^\w\s']", " ", text)
        return re.sub(r"\s+", " ", text)

    def detect_language(self, text):
        text = self.normalize(text)

        ht_words = [
            "mwen", "ou", "kijan", "koman", "bonjou",
            "bonswa", "mesi", "mèsi", "pou", "sa",
            "wi", "non", "kisa"
        ]

        fr_words = [
            "bonjour", "comment", "merci", "vous",
            "pourquoi", "avec", "je", "suis", "mon"
        ]

        en_words = [
            "hello", "what", "how", "thank", "you",
            "the", "is", "are", "your", "can"
        ]

        scores = {
            "ht": sum(w in text.split() for w in ht_words),
            "fr": sum(w in text.split() for w in fr_words),
            "en": sum(w in text.split() for w in en_words)
        }

        if max(scores.values()) == 0:
            return "ht"

        return max(scores, key=scores.get)

    def detect_intent(self, text):
        normalized = self.normalize(text)

        for intent, keywords in self.patterns.items():
            for keyword in keywords:
                if self.normalize(keyword) in normalized:
                    return intent

        return "unknown"

    def think(self, message):
        if not message.strip():
            return "Tanpri, ekri yon mesaj."

        language = self.detect_language(message)
        intent = self.detect_intent(message)

        if intent == "unknown":
            unknown = {
                "ht": "Mwen poko konnen kijan pou m reponn kesyon sa a. "
                      "M ap bezwen plis devlopman.",
                "fr": "Je ne sais pas encore répondre à cette question. "
                      "Je dois encore être développé.",
                "en": "I don't know how to answer that yet. "
                      "I still need more development."
            }
            return unknown[language]

        options = self.responses[intent].get(
            language,
            self.responses[intent]["ht"]
        )

        return random.choice(options)

