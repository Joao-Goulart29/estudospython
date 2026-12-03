import random 
def sortear_palavra (): 
    try: 
        with open ("palavras.txt", "r") as F:
            conteudo = F.readlines() 
        palavras_limpas = [] 
        for palavra in conteudo:
            palavra = palavra.strip()
            if palavra.isalpha():
                palavras_limpas.append (palavra)
        return random.choice(palavras_limpas)
    except FileNotFoundError: 
        print ("Arquivo de palavras não encontrado") 
        return None 
def exibir_letras_usadas (usadas):
    if usadas:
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
def processar_chute_letra (chute, usadas, palavra_secreta, progresso, tentativas):
    usadas.append (chute)
    if chute in palavra_secreta:
        print ("Você acertou uma letra!")
        for i , letra in enumerate (palavra_secreta):
            if letra == chute:
                progresso [i] = chute
    else: 
        tentativas -=1
        print ("Você errou uma letra!")
    return tentativas
def exibir_progresso (progresso, tentativas, usadas):
    exibir_forca (tentativas)
    print ("Palavra:", " ".join(progresso))
    print ("Tentativas restantes:", tentativas)
    exibir_letras_usadas (usadas)
def verificar_vitoria (progresso):
    if '_' not in progresso: 
        return True
    return False
def exibir_forca (tentativas):
    if tentativas == 3:
        print ("""
    |
""")
    elif tentativas == 2:
        print (r"""
    |
    O
    """)  
    elif tentativas == 1:
        print (r"""
        |
        O
       / \
        |
        """)  
    elif tentativas == 0: 
        print (r"""
        |
        O
       / \
        |
       / \
                """) 
def jogar (palavra_secreta):
    progresso = ["_"]*len(palavra_secreta)
    usadas = []
    tentativas = 3 
    while tentativas >0 :
        exibir_progresso (progresso, tentativas, usadas)
        chute = receber_chute (usadas)
        tentativas = processar_chute_letra (chute, usadas, palavra_secreta, progresso, tentativas)
        if verificar_vitoria (progresso): 
                exibir_progresso (progresso, tentativas, usadas)
                print ("Você acertou a palavra secreta")
                print ("A palavra secreta é:", palavra_secreta)
                break
    else:
        exibir_progresso (progresso, tentativas, usadas)
        print ("Você perdeu! A palavra secreta era:" , palavra_secreta) 
def main (): 
    print ("Desafio do Jogo da Forca")
    print ("Boa sorte!")
    print ("Carregando palavras do jogo...")
    while True:
        palavra_secreta = sortear_palavra()
        if palavra_secreta is None:
            print ("Não foi possível iniciar o jogo")
            print ("Verifique se o nome do arquivo está correto")
            return
        jogar (palavra_secreta)
        while True:
            resposta = input ("Deseja jogar novamente ? (s/n)")
            if resposta.lower() == "s":
                break
            elif resposta.lower() == "n":
                return
            else:
                print ("Apenas 's' ou 'n' são aceitos") 
if __name__ == "__main__":
    main()