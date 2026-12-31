import pygame
from codigos.sprites import *

class Jogador:

    def __init__(self, personagem, x, y, parametros):

        self.x = x
        self.y = y

        self.altura = 60
        self.tamanho = 40
        self.image= personagem
        self.rect = self.image.get_rect()
        self.rect = pygame.Rect(self.x, self.y, self.tamanho, self.altura)

        self.vel_y = 0
        self.colidiu = False
        self.dy = 0

        self.pulo = parametros[0]
        self.GRAVIDADE = parametros[1]
        self.movimento_lateral =parametros[2]

    def desenhar(self, TELA):
        TELA.blit(self.image, self.rect)

    def movimentar(self, LARGURA, ALTURA, PLATAFORMAS, ITENS):
        self.scrollar = 0
        self.dx = 0
        self.dy = 0
        pontuacao = 0
        self.scrollar_tamanho = 200

        key = pygame.key.get_pressed()
        if key[pygame.K_a] or key[pygame.K_LEFT]:
            self.dx -= self.movimento_lateral
        if key[pygame.K_d] or key[pygame.K_RIGHT]:
            self.dx += self.movimento_lateral

        if self.vel_y < 20:
            self.vel_y += self.GRAVIDADE
        self.dy += self.vel_y

        if self.rect.x + self.dx >= LARGURA:
            self.rect.x = 0
        elif self.rect.x + self.dx < 0:
            self.rect.x = LARGURA - self.tamanho

        for plataformas in PLATAFORMAS:
            if plataformas.rect.colliderect(
                self.rect.x, self.rect.y + self.dy, self.tamanho, self.altura
            ):
                if self.rect.bottom < plataformas.rect.centery:
                    if self.vel_y >= 0:
                        som_pulo.play()
                        self.rect.bottom = plataformas.rect.top
                        self.dy = 0
                        self.vel_y = self.pulo

        for item in ITENS:
            if item.mola and item.rect.colliderect(self.rect.x, self.rect.y + self.dy, self.tamanho, self.altura):
                if self.rect.bottom < item.rect.centery:
                    if self.vel_y >= 0:
                        som_mola.play()
                        self.rect.bottom = item.rect.top
                        self.dy = 0
                        self.vel_y = self.pulo*2

        if self.rect.top <= self.scrollar_tamanho and self.vel_y < 0:
            self.scrollar = -self.dy
            pontuacao = -self.scrollar
            pontuacao = int(pontuacao)

        self.rect.x += self.dx
        self.rect.y += self.dy + self.scrollar

        return self.scrollar, pontuacao
