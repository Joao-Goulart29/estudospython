print ("jogo da forca em construcao")
palavra_secreta = "python"
while True:
    chute = input ("seu chute:")
    if chute == palavra_secreta:
        print ("acertou")
        break
    else:
        print ("errou")
