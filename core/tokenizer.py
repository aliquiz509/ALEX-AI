
import re
import unicodedata


class AlexTokenizer:

    def normalize(self, text):
        text = unicodedata.normalize("NFC", text)
        text = text.lower().strip()
        text = re.sub(r"[^\w\s']", " ", text)
        text = re.sub(r"\s+", " ", text)
        return text

    def encode(self, text):
        normalized = self.normalize(text)
        return normalized.split()

    def vocabulary(self, sentences):
        words = set()

        for sentence in sentences:
            words.update(self.encode(sentence))

        return {
            word: index
            for index, word in enumerate(sorted(words))
        }

    def decode(self, tokens):
        return " ".join(tokens)


if __name__ == "__main__":
    tokenizer = AlexTokenizer()

    examples = [
        "Bonjou ALEX AI",
        "Mwen vle kreye yon entèlijans atifisyèl",
        "Hello, how are you?",
        "Bonjour, comment allez-vous?"
    ]

    vocab = tokenizer.vocabulary(examples)

    print("ALEX AI TOKENIZER")
    print("-----------------")
    print("Vokabilè:", vocab)
    print("Tokens:", tokenizer.encode(examples[0]))

