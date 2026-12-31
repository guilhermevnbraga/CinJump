import pygame
from pygame.locals import *
from random import *
import sys
import pygame as pg
from codigos.sprites import *
from codigos.classes import *
from codigos.player import *
from codigos.game_logic import *

pontuacao_recorde = 0
LARGURA = 600
ALTURA = 800
FPS = 60
pygame.init()
pygame.display.set_caption('Cin Jump')
fonte = pygame.font.SysFont("Comic Sans MS", 20, True, True)
TELA = pygame.display.set_mode((LARGURA, ALTURA))
clock = pygame.time.Clock()

selecionou = False
personagem_escolhido = ''
pontuacao_recorde = 0
parametros =[]

def recorde_def(pontuação):
    global pontuacao_recorde
    if pontuação > pontuacao_recorde:
        pontuacao_recorde = pontuação
    return pontuacao_recorde

def comeco():
    global selecionou, personagem_escolhido
    pygame.mixer.music.load('./sounds/musica_fundo.wav')
    pygame.mixer.music.play(-1)
    menu_image = pygame.image.load("./images/menu.png")
    fundo = pygame.transform.scale(menu_image, (600, 800))
    fundo_ret = fundo.get_rect()
    fundo_ret = pygame.Rect(0, 0, 15, 15)
    TELA.blit(fundo, fundo_ret)
    menu()

def menu():
    global selecionou, personagem_escolhido
    while True:

        botao_jogar = Button(jogar, 290, 500)
        botao_sair = Button(sair, 290, 700)
        botao_selecionar = Button(personagem_seletor, 290, 600)

        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if evento.type == pygame.MOUSEBUTTONDOWN:

                verifica_jogar = botao_jogar.clique(pygame.mouse.get_pos())
                verifica_sair = botao_sair.clique(pygame.mouse.get_pos())
                verifica_selecao = botao_selecionar.clique(pygame.mouse.get_pos())
                if verifica_sair:
                    pygame.quit()
                    sys.exit()
                if verifica_jogar and not selecionou:
                    selecionar_personagem()
                elif verifica_jogar and selecionou:
                    main(personagem_escolhido)
                if verifica_selecao:
                    selecionar_personagem()

        if pontuacao_recorde == 0:
            recorde_mensagem = "Jogue a primeira vez para vermos seu melhor"
            fonte = pygame.font.SysFont("Comic Sans MS", 25, True, True)
        else:
            recorde_mensagem = f"RECORDE PESSOAL: {pontuacao_recorde}"
            fonte = pygame.font.SysFont("Comic Sans MS", 25, True, True)
        recorde_mensagem_surface = fonte.render(recorde_mensagem, True, (219, 30, 47))
        TELA.blit(recorde_mensagem_surface, (25, 25))

        botao_jogar.update(TELA)
        botao_sair.update(TELA)
        botao_selecionar.update(TELA)
        pygame.display.update()

def selecionar_personagem():
    global selecionou, personagem_escolhido, parametros

    imagem_selecao = pygame.image.load("./images/selecao.png")
    fundo_selecao = pygame.transform.scale(imagem_selecao, (600, 800))
    fundo_rect = fundo_selecao.get_rect()
    fundo_rect = pygame.Rect(0, 0, 15, 15)
    TELA.blit(fundo_selecao, fundo_rect)
    while True:

        stefan_select = Button(stefan_selecionar, 70, 469)
        anjolina_select = Button(anjolina_selecionar, 222, 469)
        ricardo_select = Button(ricardo_selecionar, 377, 469)
        sergio_select = Button(sergio_selecionar, 533, 469)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.MOUSEBUTTONDOWN:
                verificar_stefan = stefan_select.clique(pygame.mouse.get_pos())
                verificar_anjolina = anjolina_select.clique(pygame.mouse.get_pos())
                verificar_ricardo = ricardo_select.clique(pygame.mouse.get_pos())
                verificar_sergio = sergio_select.clique(pygame.mouse.get_pos())
                if verificar_stefan:
                    selecionou = True
                    personagem_escolhido = stefan_player
                    parametros =[-27, 1, 10]
                    main(personagem_escolhido)
                if verificar_anjolina:
                    selecionou = True
                    personagem_escolhido = anjolina_player
                    parametros =[-40, 1.5, 10]
                    main(personagem_escolhido)
                if verificar_ricardo:
                    selecionou = True
                    personagem_escolhido = ricardo_player
                    parametros =[-25, 1, 18]
                    main(personagem_escolhido)
                if verificar_sergio:
                    selecionou = True
                    personagem_escolhido = sergio_player
                    parametros =[-25, 0.8, 10]
                    main(personagem_escolhido)

        stefan_select.update(TELA)
        anjolina_select.update(TELA)
        ricardo_select.update(TELA)
        sergio_select.update(TELA)
        pygame.display.update()

def game_over(pontuacao, player):

    pygame.mixer.music.stop()
    player.GRAVIDADE = 0

    imagem = pygame.image.load('./images/gameover.png')
    imagem = pygame.transform.scale(imagem, [LARGURA, ALTURA])
    retangulo = imagem.get_rect()
    retangulo = pygame.Rect(0, 0, 15, 15)
    TELA.blit(imagem, retangulo)

    mensagem, x = mensagem_gameover(pontuacao)
    pontuacao_mensagem = f'PONTUAÇÃO {pontuacao}'
    posicao = len(pontuacao_mensagem)*15
    posicao = (600 - posicao)/2
    fonte_grande = pygame.font.SysFont("Comic Sans MS", 25, True, True)
    mensagem_format = fonte_grande.render(mensagem, True, (219, 30, 47))
    pontuacao_format = fonte_grande.render(pontuacao_mensagem, True, (219, 30, 47))
    TELA.blit(pontuacao_format, (posicao, 30))
    TELA.blit(mensagem_format, (x, 80))

    pygame.display.update()

    keys = pg.key.get_pressed()
    if keys[pg.K_SPACE]:
        comeco()
    if keys[pg.K_ESCAPE]:
        pygame.quit()
        sys.exit()

def mensagem_gameover(pontuacao):
    if pontuacao <= 5000:
        mensagem = "Reprovado!"
        x = 250
    elif pontuacao <= 10000:
        mensagem = "Ficou na final..."
        x = 200
    elif pontuacao <= 20000:
        mensagem = "DOPE! Mas ainda dá para melhorar"
        x = 105
    elif pontuacao <= 30000:
        mensagem = "CRAZY! Continue pulando!"
        x = 140
    elif pontuacao <= 40000:
        mensagem = "BADASS! Tirou 10 em IP com essa pontuação"
        x = 25
    elif pontuacao <= 50000:
        mensagem = "APOCALYPTIC! Joga muito!"
        x = 140
    elif pontuacao <= 60000:
        mensagem = "SAVAGE! Você ultrapassou César!"
        x = 105
    elif pontuacao <= 70000:
        mensagem = "SICK SKILLS! VOA MULEKE!"
        x = 130
    elif pontuacao >= 70001 and pontuacao < 100000:
        mensagem = "SSSTYLISH! Já pode tirar o diploma!"
        x = 60
    elif pontuacao >= 100000:
        mensagem = "A quanto tempo você está aqui?"
        x = 105

    return mensagem, x

def main(personagem):

    backgr = pygame.image.load('./images/fundo.png')
    backgr = pygame.transform.scale(backgr, [LARGURA, ALTURA])
    backgr_ret = backgr.get_rect()
    backgr_ret = pygame.Rect(0, 0, 15, 15)

    moedas = 0
    vidas = 0
    diamantes = 0
    pontuacao = 0

    MAX_PLATAFORMAS = 20
    espacamento = [100, 150]
    plataformas = gerar_plataformas(MAX_PLATAFORMAS)
    dados = construir_mapa(plataformas, LARGURA, ALTURA)
    scrollar = 0
    rodar = True

    X_PLAYER = dados["plataforma"][0].rect.left + 30
    Y_PLAYER = dados["plataforma"][0].rect.top - 60
    player = Jogador(personagem, X_PLAYER, Y_PLAYER, parametros)
    gameover = False
    while rodar:

        for event in pygame.event.get():
            if event.type == pygame.QUIT or pygame.key.get_pressed()[K_ESCAPE]:
                pygame.quit()
                sys.exit()
            if pygame.key.get_pressed()[K_g]:
                gameover = True

                player.rect.y = 1000
                player.vel_y = 1000
        TELA.blit(backgr, backgr_ret)

        player.desenhar(TELA)
        scrollar, pontuacao_somar = player.movimentar(LARGURA, ALTURA, dados["plataforma"], dados["itens"])
        pontuacao -= pontuacao_somar
        recorde_def(pontuacao)

        if player.rect.bottom >= 780 and not gameover:
            perdervida.play()
            if vidas >= 1:
                vidas -= 1
                player.vel_y = -60
            else:
                player.rect.y = 1000
                gameover = True

        if gameover:
            game_over(pontuacao, player)

        else:
            render_mapa(dados["plataforma"], dados["itens"], LARGURA, TELA, scrollar)

            plataforma_infinita(dados, MAX_PLATAFORMAS, espacamento, pontuacao, LARGURA)

            espacamento1 = atualizar_dificuldade(pontuacao)
            if espacamento1 is not None:
                espacamento = espacamento1
            coletou = update_mapa(dados["plataforma"], dados["itens"], player)
            if coletou == "moeda":
                moedas += 1
                som_moeda.play()
                pontuacao += 100
            elif coletou == "diamante":
                som_diamante.play()
                diamantes += 1
                pontuacao += 500
            elif coletou == "vida" and vidas < 3:
                som_vida.play()
                vidas += 1

            TELA.blit(imagem_moeda_contador, (10, 10))
            mensagem_format = fonte.render(f"x {moedas}", True, (254, 225, 86))
            TELA.blit(mensagem_format, (50, 10))

            TELA.blit(imagem_vida_contador, (10, 90))
            mensagem2_format = fonte.render(f"x {vidas}", True, (203, 56, 51))
            TELA.blit(mensagem2_format, (50, 90))

            TELA.blit(imagem_diamante_contador, (10, 50))
            mensagem3_format = fonte.render(f"x {diamantes}", True, (90, 203, 255))
            TELA.blit(mensagem3_format, (50, 50))
            fonte2 = pygame.font.SysFont("Comic Sans MS", 30, True, True)

            mensagem4_format = fonte2.render(f"{pontuacao}", True, (128, 0, 0))
            TELA.blit(mensagem4_format, (12, 130))
            pygame.display.update()
            clock.tick(FPS)

    pygame.quit()

comeco()
