from nltk.chat.util import Chat, reflections

dialog = [
    ["bonjour", ["bonjour, puis-je vous aider ?"]],
    ["mon nom est (.*)", ["salut %1 !", "enchanté %1 !"]],
    ["qui est tu", ["je suis un simple chatbot"]],
    ["comment tu vas", ["je vais bien merci, et toi ?"]],
    ["au revoir", ["au revoir, bonne journée !"]],
]

chatbot = Chat(dialog, reflections)
chatbot.converse()