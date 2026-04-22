from nltk.chat.util import Chat, reflections

dialog = [
    # Algorithmique
    ["c est quoi un algorithme", ["Un algorithme c est une suite d instructions pour résoudre un problème, comme une recette de cuisine."]],
    ["c est quoi une boucle", ["Une boucle permet de répéter une instruction plusieurs fois. Ex: for, while."]],

    # Python
    ["comment afficher en python", ["En Python tu utilises print() . Exemple: print('bonjour')"]],
    ["c est quoi une liste en python", ["Une liste en Python stocke plusieurs valeurs. Exemple: ma_liste = [1, 2, 3]"]],

    # Java
    ["comment afficher en java", ["En Java tu utilises System.out.println() . Exemple: System.out.println('bonjour')"]],
    ["c est quoi une classe en java", ["Une classe en Java est un modèle pour créer des objets. C est la base de la programmation orientée objet."]],

    # Go
    ["comment afficher en go", ["En Go tu utilises fmt.Println() . Exemple: fmt.Println('bonjour')"]],
    ["c est quoi go", ["Go est un langage créé par Google, rapide et simple, souvent utilisé pour les serveurs et les APIs."]],

    # Base de données
    ["c est quoi sql", ["SQL est un langage pour communiquer avec une base de données. Tu peux créer, lire, modifier et supprimer des données."]],
    ["c est quoi une base de donnees", ["Une base de données stocke des informations de manière organisée pour pouvoir les retrouver facilement."]],

    # Sécurité
    ["c est quoi le chiffrement", ["Le chiffrement transforme des données en code illisible pour les protéger."]],
    ["c est quoi une faille xss", ["XSS est une attaque où un hacker injecte du code malveillant dans une page web."]],

    # Infra
    ["c est quoi un serveur", ["Un serveur est un ordinateur qui fournit des services à d autres ordinateurs sur un réseau."]],
    ["c est quoi docker", ["Docker permet d emballer une application avec tout ce dont elle a besoin pour tourner n importe où."]],

    # General
    ["bonjour", ["Bonjour ! Je suis ton assistant pédagogique Ynov. Pose moi une question sur tes cours !"]],
    ["au revoir", ["Bonne continuation dans tes études !"]],
    ["aide", ["Tu peux me poser des questions sur Python, Java, Go, Algorithmique, les bases de données, la sécurité ou l infra."]],
]

chatbot = Chat(dialog, reflections)
print("Chatbot Educatif Ynov - tape 'aide' pour savoir quoi demander")
chatbot.converse()