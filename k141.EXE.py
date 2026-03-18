meme_dict = {
    'CRINGE': 'Algo vergomhoso ou constrangedor',
    'STALFEAR': 'Invertigar a vida de alguém online',
    'VDD': 'Abreviação da palavra "verdade"',
    'BISCOITAR': 'Postar que está constantemente criticando os outros',
    'HATER': 'Pessoa que está constantemente criticando os outros',
    'VLW': 'Abreviação da palavra "valeu"',
}
word = input("Digite uma palavra moderna que você não entende (escreva todo a palavra em letras maiúsculas): ")
if word in meme_dict.keys():
    print(meme_dict[word])
else:
    print('Não possui está', word, "no dicionario; escreva outra palavra.")
    word = input("Digite uma palavra moderna que você não entende (escreva todo a palavra em letras maiúsculas): ")
