print ("jogo da forca em construcao")
palavra_secreta = "python"
tentativas = 3
while tentativas >0 :
    chute = input ("seu chute:") 
    tentativas -=1
    print (tentativas)
    if chute == palavra_secreta:
        print ("Parabéns !!! Você acertou a palavra secreta!!!")
        break
    else:
        print ("errou")
else:
    print ("fim de jogo kkkkk")