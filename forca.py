print ("Jogo da forca em construcao")
palavra_secreta = "python"
progresso = list ("______")
tentativas = 3
while tentativas >0 :
    print (("".join)(progresso))
    chute = input ("Digite uma letra:") .lower()
    print (tentativas)
    if len (chute) !=1 or not chute.isalpha():
        print ("Digite apenas uma letra")
        continue
    if chute in palavra_secreta:
        print ("Você acertou uma letra!")
        for i , letra in enumerate (palavra_secreta):
            if letra == chute:
                progresso [i] = chute
    else:
        tentativas -=1
        print ("errou")
else:
    print ("fim de jogo kkkkk")