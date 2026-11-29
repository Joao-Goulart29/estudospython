import random 
print ("Jogo da forca em construcao")
palavras = ["python", "café", "leite"]
palavra_secreta = random.choice(palavras)
progresso = ["_"]*len(palavra_secreta)
usadas = []
tentativas = 3 
while tentativas >0 :
    print (("".join)(progresso))
    print ("Tentativas restantes" , tentativas)
    print ("Letras usadas", "," .join (usadas))
    chute = input ("Digite uma letra:").lower()
    if len (chute) !=1 or not chute.isalpha():
        print ("Digite apenas uma letra")
        continue
    if chute in usadas: 
        print ("você já usou essa letra")
        continue
    usadas.append(chute)
    if chute in palavra_secreta:
        print ("Você acertou uma letra!")
        for i , letra in enumerate (palavra_secreta):
            if letra == chute:
                progresso [i] = chute
        if '_' not in progresso: 
            print ("Você acertou a palavra secreta")
            print ("A palavra secreta é:", palavra_secreta)
            break
    else:
        tentativas -=1
        print ("errou")
else:
    print ("fim de jogo")