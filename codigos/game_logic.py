from codigos.sprites import *
from codigos.classes import *

def gerar_plataformas(MAX_PLATAFORMAS):
    PLATAFORMAS = []
    for p in range(0, MAX_PLATAFORMAS):
        plataforma_aleatoria = choice(cores_plataforma["cores totais"])
        PLATAFORMAS.append(plataforma_aleatoria)
    return PLATAFORMAS

def construir_mapa(LISTA_PLATAFORMAS, LARGURA, ALTURA):
    dados = {
        "plataforma": [],
        "itens": [],
    }
    P_Y = ALTURA - 60
    for i, cor_lista in enumerate(LISTA_PLATAFORMAS):
        P_L = 100
        P_X = randint(10, LARGURA - 110)
        cor = cores_plataforma["verde"] if i == 0 else cores_plataforma[cor_lista]
        nova_plataforma = Plataforma(P_X, P_Y, P_L, cor)
        dados["plataforma"].append(nova_plataforma)
        if cor != cores_plataforma["azul"]:
            item = Item(nova_plataforma, cor, i, 0)
            dados["itens"].append(item)
        P_Y -= 30 + randint(30, 150)
    return dados

def update_mapa(plataformas, itens, R_PLAYER):

    for plataforma, i in zip(plataformas, range(len(plataformas))):
        if plataforma.get_cor() == cores_plataforma[
            "vermelho"
        ] and plataforma.sumir_vermelho(R_PLAYER):
            plataformas.pop(i)

    for item, i in zip(itens, range(len(itens))):
        if item.get_cor() != cores_plataforma["cinza"] and item is not None:
            if item.sumir_item(R_PLAYER, item):
                itens.pop(i)
                return (
                    "moeda"
                    if item.get_cor() == cores_plataforma["dourado"]
                    else (
                        "diamante"
                        if item.get_cor() == cores_plataforma["ciano"]
                        else (
                            "vida"
                            if item.get_cor() == cores_plataforma["roxo"]
                            else False
                        )
                    )
                )
    return False

def render_mapa(plataformas, items, LARGURA, TELA, scrollar):

    for i in range(len(plataformas) - 1, -1, -1):
        plataforma = plataformas[i]

        if i < len(items):
            item = items[i]
            deletar_item = item.scrollar_item(scrollar)
            if deletar_item:
                items.pop(i)
            else:
                item.desenho(TELA)

        plataforma.mover_azul(LARGURA)
        deletar_plataforma = plataforma.scrollar_tela(scrollar)
        if deletar_plataforma:
            plataformas.pop(i)
        else:
            plataforma.desenhar(TELA)

def plataforma_infinita(dados, MAX_PLATAFORMAS, espacamento, pontuacao, LARGURA):

    while len(dados["plataforma"]) < MAX_PLATAFORMAS:

        nova_plataforma = choice(cores_plataforma["cores totais"])
        ultima_plataforma = dados["plataforma"][-1]

        P_X = randint(10, LARGURA - 110)
        P_Y = ultima_plataforma.rect.top - randint(espacamento[0], espacamento[1])
        P_L = 100

        cor = cores_plataforma[nova_plataforma]
        nova_plat = Plataforma(P_X, P_Y, P_L, cor)
        dados["plataforma"].append(nova_plat)

        if cor != cores_plataforma["azul"]:
            novo_item = Item(nova_plat, cor, len(dados["plataforma"]), pontuacao)
            dados["itens"].append(novo_item)

def atualizar_dificuldade(pontuacao):

    if 10000 <= pontuacao < 15000 and cores_plataforma['cores totais'][0] != 'vermelho':
        cores_plataforma['cores totais'][0] = 'vermelho'
        return [130,160]
    elif 15000 <= pontuacao < 20000 and cores_plataforma['cores totais'][2] != 'vermelho':
        cores_plataforma['cores totais'][2] = 'vermelho'
        return [150,170]
    elif 20000 <= pontuacao < 25000 and cores_plataforma['cores totais'][3] != 'vermelho':
        cores_plataforma['cores totais'][3] = 'vermelho'
        return [170,190]
    elif 25000 <= pontuacao < 30000:
        if cores_plataforma['cores totais'][5] != 'vermelho':
            cores_plataforma['cores totais'][5] = 'vermelho'
        if cores_plataforma['cores totais'][6] != 'vermelho':
            cores_plataforma['cores totais'][6] = 'vermelho'
        return [190,200]
    elif 30000 <= pontuacao < 50000 and cores_plataforma['cores totais'][11] != 'vermelho':
        cores_plataforma['cores totais'][11] = 'vermelho'
        return [200,230]
    elif pontuacao >= 50000 and cores_plataforma['cores totais'][0] != ['vermelho']:
        cores_plataforma['cores totais'] = ['vermelho',"azul", 'vermelho', 'azul',"azul", 'vermelho', 'vermelho', 'vermelho',"verde", 'vermelho', 'azul', 'vermelho', 'azul', ]
        return [230,260]
