print ("Jogo da forca em construcao")
palavra_secreta = "python"
progresso = list ("______")
tentativas = 3
while tentativas >0 :
    print (progresso)
    chute = input ("Digite uma letra:") .lower()
    print (tentativas)
    if chute in palavra_secreta:
        print ("Você acertou uma letra!")
        for letra in palavra_secreta:
            print (letra)
    else:
        tentativas -=1
        print ("errou")
else:
    print ("fim de jogo kkkkk")