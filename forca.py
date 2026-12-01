import random 
def sortear_palavra (): 
    with open ("palavras.txt", "r") as F:
        conteudo = F.readlines() 
        palavras_limpas = [] 
        for palavra in conteudo:
            palavra = palavra.strip()
            palavras_limpas.append (palavra)
    palavras = ["banana", "abacaxi", "laranja", "morango", "uva"]
    return random.choice(palavras)
def exibir_letras_usadas (usadas):
    print ("Letras usadas:", ", ".join(usadas))
def receber_chute (usadas):
    while True: 
        chute = input ("Digite uma letra:").lower()
        if len (chute) !=1 :
            print ("Só uma letra é permitida")
            continue
        if not chute.isalpha():
            print ("Digite apenas letras")
            continue
        if chute in usadas:
            print ("Você já usou essa letra")
            continue
        return chute
def processar_chute (chute, usadas,palavra_secreta, progresso, tentativas):
    usadas.append (chute)
    if chute in palavra_secreta:
        print ("Você acertou uma letra!")
        for i , letra in enumerate (palavra_secreta):
            if letra == chute:
                progresso [i] = chute
    else: 
        tentativas -=1
        print ("Você errou")
    return tentativas
def exibir_estado_jogo (progresso, tentativas, usadas):
    print ("Palavra:", " ".join(progresso))
    print ("Tentativas restantes:", tentativas)
    exibir_letras_usadas (usadas)
def verificar_vitoria (progresso):
    if '_' not in progresso: 
        return True
    return False
def main (): 
    print ("Jogo da forca em construcao")
    palavra_secreta = sortear_palavra() 
    progresso = ["_"]*len(palavra_secreta)
    usadas = []
    tentativas = 3 
    while tentativas >0 :
        exibir_estado_jogo (progresso, tentativas, usadas)
        chute = receber_chute (usadas)
        tentativas = processar_chute (chute, usadas, palavra_secreta, progresso, tentativas)
        if verificar_vitoria (progresso): 
                exibir_estado_jogo (progresso, tentativas, usadas)
                print ("Você acertou a palavra secreta")
                print ("A palavra secreta é:", palavra_secreta)
                break
    else:
        exibir_estado_jogo (progresso, tentativas, usadas)
        print ("fim de jogo")
if __name__ == "__main__":
    main()