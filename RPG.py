import sys


colar = False
Chave = False
vida = 100
vidatotal = 100

def bloco_zero():
    print("Você é um aventureiro em uma caverna.")
    print("Você não tem equipamentos, mas tem muita determinação e vontade de se aventurar!")
    print("Pensando nisso você tem uma escolha a ser feita:")
    bloco_um()


def bloco_um():
    print("-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-")
    print("Você chegou ao bloco 1")
    print("Esta ainda é a entrada da caverna, você consegue ver a luz solar entrando pelo buraco que você entrou.")
    print("A sua frente você vê 3 caminhos levando para 3 direções diferentes.")
    print("O que deseja fazer?")
    print("1- Seguir em Frente")
    print("2- Seguir à Direita")
    print("3- Seguir à Esquerda")
    resposta = int(input())
    if resposta == 1:
        bloco_oito()
    elif resposta == 2:
        bloco_doze()
    else:
        bloco_dois()


#seguindo a esquerda


def bloco_dois():
    print("-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-")
    print("Você chegou ao bloco 2")
    print("Você seguiu à Esquerda e está entrando mais profundamente na caverna.")
    print("As pedras vão ficando mais escuras e você só tem duas opções.")
    print("O que deseja fazer?")
    print("1- Seguir em Frente")
    print("2- Voltar")
    resposta = int(input())
    if resposta == 1:
        bloco_tres()
    else:
        bloco_um()


def bloco_tres():
    print("-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-")
    global vida, vidatotal
    print("Você chegou ao bloco 3 e encontrou um monstro!")
    print("O monstro te atacou e você perdeu 20 pontos de vida")
    print("A baixa luminosidade deixa difícil de ver o monstro que te atacou, as pedras pontiagudas no chão também podem ser um problema.")
    print("O que deseja fazer?")
    print("1- Seguir à Direita")
    print("2- Lutar contra o monstro")
    print("3- Voltar")
    vida = vida - 20
    print("Vida:",vida,"/",vidatotal,)
    resposta = int(input())
    if resposta == 1:
        bloco_quatro()
    elif resposta == 2:
        print("Você não é forte o suficiente e acaba morrendo pelo monstro.")
    else:
        bloco_dois()
       
def bloco_quatro():
    print("-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-")
    print("Você chegou ao bloco 4")
    print("Você escapou do monstro mas ainda não sabe se está salvo, aqui a luz quase não chega e é dificil saber o caminho que está seguindo.")
    print("O que deseja fazer?")
    print("1- Seguir em Frente")
    print("2- Voltar")
    resposta = int(input())
    if resposta == 1:
        bloco_cinco()
    else:
        bloco_tres()


def bloco_cinco():
    print("-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-")
    print("Você chegou ao bloco 5")
    print("Uma leve luz vindo mais profundamente na caverna te permite enxergar melhor e perceber uma rachadura na parede.")
    print("O que deseja fazer?")
    print("1- Seguir à Esquerda")
    print("2- Mexer na rachadura")
    print("3- Voltar")
    resposta = int(input())
    if resposta == 1:
        bloco_seis()
    elif resposta == 2:
        print("A rachadura escondia uma carta:")
        print("'A seguir mais fundo na caverna escondi meu maior tesouro'")
        print("Essa carta te desperta uma felicidade profunda, seria esse o seu primeiro tesouro? Você coloca a carta de volta e tem uma escolha a fazer.")
        print("O que deseja fazer?")
        print("1- Seguir à Esquerda")
        print("2- Voltar")
        resposta = int(input())
        if resposta == 1:
            bloco_seis()
        else:
            bloco_quatro()
    else:
        bloco_quatro()


def bloco_seis():
    print("-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-")
    print("Você chegou ao bloco 6")
    print("Você vê a luz cada vez mais forte, sente que está se aproximando do seu tesouro.")
    print("O que deseja fazer?")
    print("1- Seguir em Frente")
    print("2- Voltar")
    resposta = int(input())
    if resposta == 1:
        bloco_sete()
    else:
        bloco_cinco()


def bloco_sete():
    print("-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-")
    global vida, vidatotal, colar
    print("Você chegou ao bloco 7")
    print("Você encontrou a fonte da luz que via antes, é um Colar! Ele emana uma aura vivida e uma luz de esperança.")
    print("O que deseja fazer?")
    print("1- Pegar o colar")
    print("2- Voltar")
    resposta = int(input())
    if resposta == 1:
        print("Você pega o colar e sente uma força sobrenatural em todo o seu corpo")
        colar = True
        if colar == True:
            vida = vida + 20
            vidatotal = vidatotal + 20
        print("Vida:",vida,"/",vidatotal,)
        print("Você ganhou +20 de vida permanente!")
        print("O que deseja fazer?")
        print("1- Voltar ao bloco 1")
        print("2- Voltar")
        resposta = int(input())
        if resposta == 1:
            bloco_um()
        else:
            bloco_seis()
    else:
        bloco_seis()


#seguindo reto


def bloco_oito():
    print("-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-")
    print("Você chegou ao bloco 8")
    print("Você seguiu Reto e está entrando mais profundamente na caverna.")
    print("As pedras vão ficando mais escuras e você só tem duas opções.")
    print("O que deseja fazer?")
    print("1- Seguir em Frente")
    print("2- Voltar")
    resposta = int(input())
    if resposta == 1:
        bloco_nove()
    else:
        bloco_um()


def bloco_nove():
    print("-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-")
    print("Você chegou ao bloco 9")
    print("Essa parte da caverna está mais molhada, algumas pedras no chão tem musgos e você escuta um som de água pingando ao fundo.")
    print("A caverna se divide em dois caminhos.")
    print("O que deseja fazer?")
    print("1- Seguir em Frente")
    print("2- Seguir à Direita")
    print("3- Voltar")
    resposta = int(input())
    if resposta == 1:
        bloco_dez()
    elif resposta == 2:
        bloco_dezessete()
    else:
        bloco_oito()


def bloco_dez():
    print("-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-")
    print("Você chegou ao bloco 10")
    print("O barulho da água pingando só aumenta, mas sua fome por aventuras também!")
    print("O que deseja fazer?")
    print("1- Seguir à Esquerda")
    print("2- Voltar")
    resposta = int(input())
    if resposta == 1:
        bloco_onze()
    else:
        bloco_nove()


def bloco_onze():
    global colar
    print("-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-")
    print("Você chegou ao bloco 11")
    print("Na sua frente, uma parede com um buraco com espaço para algum tipo de gema.")
    if colar == False:
        print("Talvez seguindo em algum outro caminho você consiga encontrar essa gema!")
    print("O que deseja fazer?")
    print("1- Voltar")
    if colar == True:
        print("2- Inserir o Colar")
    resposta = int(input())
    if resposta == 1:
        bloco_dez()
    elif resposta == 2:
        print("Você inseriu o colar no buraco e uma porta se abriu lentamente.")
        print("Atrás da porta você avista um senhor muito sábio.")
        print("O senhor conta todos os segredos obscuros do universo para você.")
        print("Você sabe de tudo.")
        print("Você transcende o material e se torna um ser de pura energia.")
        sys.exit()


#seguir à direita


def bloco_doze():
    print("-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-")
    print("Você chegou ao bloco 12")
    print("Você seguiu à Direita e está entrando mais profundamente na caverna.")
    print("As pedras vão ficando mais escuras e você só tem duas opções.")
    print("O que deseja fazer?")
    print("1- Seguir em Frente")
    print("2- Voltar")
    resposta = int(input())
    if resposta == 1:
        bloco_treze()
    else:
        bloco_um()


def bloco_treze():
    print("-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-")
    print("Você chegou ao bloco 13")
    print("A caverna parece estranhamente iluminada, talvez sejam os cristais brilhantes em todas as partes.")
    print("O que deseja fazer?")
    print("1- Seguir à Esquerda")
    print("2- Voltar")
    resposta = int(input())
    if resposta == 1:
        bloco_quatorze()
    else:
        bloco_doze()
       
def bloco_quatorze():
    print("-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-")
    print("Você chegou ao bloco 14")
    print("Os cristais ficam cada vez maiores, está tudo muito claro e o ambiente é agradável.")
    print("A caverna se divide em dois caminhos.")
    print("O que deseja fazer?")
    print("1- Seguir em Frente")
    print("2- Seguir à Direita")
    print("3- Voltar")
    resposta = int(input())
    if resposta == 1:
        bloco_quinze()
    elif resposta == 2:
        bloco_dezessete()
    else:
        bloco_treze()


def bloco_quinze():
    print("-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-")
    print("Você chegou ao bloco 15")
    print("Os cristais agora estão tão grandes que a passagem é difícil.")
    print("O que deseja fazer?")
    print("1- Seguir à Direita")
    print("2- Voltar")
    resposta = int(input())
    if resposta == 1:
        bloco_dezesseis()
    else:
        bloco_quatorze()


def bloco_dezesseis():
    global Chave
    print("-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-")
    print("Você chegou ao bloco 16")
    print("Depois de passar por alguns cristais complicados, você se encontra em algum tipo de santuário.")
    print("No meio da sala um cristal em formato de pedestal segura uma Chave.")
    print("O que deseja fazer?")
    print("1- Pegar a Chave")
    print("2- Voltar")
    resposta = int(input())
    if resposta == 1:
        print("Você pega a chave, ela é grande e parece abrir algo importante.")
        Chave = True
        print("O que deseja fazer?")
        print("1- Voltar ao bloco 1")
        print("2- Voltar")
        resposta = int(input())
        if resposta == 1:
            bloco_um()
        else:
            bloco_quinze()
    else:
        bloco_quinze


def bloco_dezessete():
    global Chave
    if Chave == True:
        print("-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-")
        print("Você chegou ao bloco 17")
        print("Esse bloco divide duas partes da caverna, uma das partes é mais molhada e a outra tem vários cristais.")
        print("O que mais chama sua atenção é um grande e antigo alçapão no centro da sala.")
        print("O que deseja fazer?")
        print("1- Seguir para o bloco 14")
        print("2- Seguir para o bloco 9")
        print("3- Abrir o Alçapão")
        resposta = int(input())
        if resposta == 1:
            bloco_quatorze()
        elif resposta == 2:
            bloco_nove()
        elif resposta == 3:
            print("Você abre o alçapão e uma força te puxa violentamente, você está no escuro absoluto, fadado a vagar pela eternidade em um local completamente escuro.")
            sys.exit()
    else:
        print("-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-")
        print("Você chegou ao bloco 17")
        print("Esse bloco divide duas partes da caverna, uma das partes é mais molhada e a outra tem vários cristais.")
        print("O que mais chama sua atenção é um grande e antigo alçapão no centro da sala.")
        print("O que deseja fazer?")
        print("1- Seguir para o bloco 14")
        print("2- Seguir para o bloco 9")
        resposta = int(input())
        if resposta == 1:
            bloco_quatorze()
        elif resposta == 2:
            bloco_nove()


if vida == 0:
    print("Você acabou perdendo toda sua vida, que pena, talvez em outra realidade você consiga chegar ao final.")
    sys.exit()


print("-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-")
print("Bem-Vindo(a)")
print("Deseja:")
print("1- JOGAR")
print("2- SAIR")
jogar = int(input())
if jogar == 1:
    print("Lembre-se de utilizar apenas números conforme as opções mostradas em cada cena.")
    bloco_zero()
else:
    print("Você decide não explorar, não sinta vergonha, o mundo de aventuras não é pra todos!")
    sys.exit()