# CIn Jump

<div>
    <img alt="GitHub commit activity" src="https://img.shields.io/github/commit-activity/t/guilhermevnbraga/CinJump">
    <img alt="Último commit" src="https://img.shields.io/github/last-commit/guilhermevnbraga/CinJump">
    <img alt="Tamanho do repositório" src="https://img.shields.io/github/repo-size/guilhermevnbraga/CinJump">
    <img alt="Github contributors" src="https://img.shields.io/github/contributors/guilhermevnbraga/CinJump">
    <img alt="GitHub top language" src="https://img.shields.io/github/languages/top/guilhermevnbraga/CinJump">
    <img alt="License" src="https://img.shields.io/github/license/guilhermevnbraga/CinJump">
</div>

## Sobre

O **CIn Jump** é um jogo em Python com pygame, inspirado no Doodle Jump, desenvolvido como projeto final da cadeira de Introdução à Programação do curso de Ciência da Computação da UFPE. O jogador pula em plataformas verticais infinitas atrás da maior pontuação, com personagens e referências do Centro de Informática.

Desenvolvedores: Arthur Rocha Campos, Elisson Dias de Oliveira, Guilherme José da Silva, Guilherme Vinícius Nigro Braga, Ruan Alexandre Ferreira da Silva e Vitor Lacerda.

<img src="./images/home.jpeg" alt="Tela inicial" width="300">
<img src="./images/game1.jpeg" alt="Gameplay" width="300">

## Funcionalidades

- **Personagens:** Stefan (pulo mais alto), Anjolina (pulo muito mais alto, com gravidade maior), Ricardo (maior velocidade lateral) e Sérgio (gravidade menor).
- **Coletáveis:** moedas (+100 pontos), diamantes (+500 pontos) e vidas (permitem sobreviver a uma queda, até 3).
- **Plataformas:** normal, vermelha (quebra após o pulo), azul (se move, com 6 velocidades) e com mola (pulo mais alto).
- **Dificuldade:** mais plataformas que quebram e maior espaçamento conforme a pontuação cresce.
- **Recorde:** a maior pontuação fica no menu enquanto o jogo estiver aberto.
- **Fim de jogo:** mensagem de acordo com a pontuação final.

Controles: setas ou A e D para mover, mouse para os botões, G para encerrar a partida, Espaço para voltar ao menu e Esc para sair.

## Tecnologias Utilizadas

- Python
- pygame

## Como Executar o Projeto localmente

Pré-requisitos: Python 3 e pip.

```bash
git clone https://github.com/guilhermevnbraga/CinJump.git
cd CinJump
pip install pygame
python main.py
```

Execute o comando na raiz do projeto, pois as imagens e os sons são carregados por caminhos relativos.
