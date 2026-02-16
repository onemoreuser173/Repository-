meme_dict = {
             "CRINGE": "Algo vergonhoso ou constrangedor",
             "STALKEAR": "Investigar a vida de alguém online",
             "BISCOITAR": "postar algo apenas para chamar a atenção",
             "HATER":  "pessoa que está constantemente criticando os outros",
             "BETA":   "pessoa que ", } 

word = input("Digite uma palavra moderna que você não entende (escreva todo a palavra em letras maiúsculas):")
if word in meme_dict.keys():
   print(meme_dict[word]) 
else:
    print("essa palava nao exite ou nao foi adisonada aos nossos araquivos")
