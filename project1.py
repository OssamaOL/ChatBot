from nltk.chat.util import Chat, reflections

dialog = [
    ["quelles sont les filieres", ["Ynov propose : Informatique, Business, Communication, Architecture et Design."]],
    ["quels sont les campus", ["Les campus Ynov au Maroc sont situés à Casablanca et Rabat."]],
    ["comment s inscrire", ["Tu peux t inscrire sur le site officiel : maroc.ynov.com"]],
    ["quels sont les modules de (.*)", ["Les modules de %1 incluent des cours théoriques et pratiques. Contacte l administration pour plus de détails."]],
    ["c est quoi (.*)", ["%1 est une filière proposée par Ynov. Tu veux plus d infos ?"]],
    ["les frais de scolarite", ["Les frais varient selon la filière. Contacte l école directement pour les tarifs."]],
    ["bonjour", ["Bonjour ! Bienvenue sur le chatbot Ynov Campus. Comment puis-je vous aider ?"]],
    ["au revoir", ["Au revoir ! N hésitez pas à revenir si vous avez des questions."]],
]

chatbot = Chat(dialog, reflections)
print("Chatbot Ynov Campus - Tapez 'au revoir' pour quitter")
chatbot.converse()