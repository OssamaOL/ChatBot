import nltk
from nltk.chat.util import Chat, reflections

pairs = [
    (r"Bonjour", ["Bonjour, comment puis-je vous aider ?"]),
    (r"Quel est ton nom ?", ["Je suis un chatbot IA"]),
    (r"Comment ça va ?", ["Je vais bien, merci ! Et vous ?"]),
    (r"Quitter", ["À bientôt !"]),
]

chatbot = Chat(pairs, reflections)
chatbot.converse()