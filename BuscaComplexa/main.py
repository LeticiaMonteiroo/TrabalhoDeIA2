import pygame
import heapq
import math

# =========================================================
# CONFIGURAÇÕES INICIAIS
# =========================================================

pygame.init()

LARGURA = 900
JANELA = pygame.display.set_mode((LARGURA, LARGURA))
pygame.display.set_caption("Busca Complexa - A* Inteligente")

# =========================================================
# CORES
# =========================================================

VERMELHO = (255, 80, 80)       # nós visitados
VERDE = (0, 255, 140)          # nós na fronteira
AZUL = (0, 200, 255)           # destino
AMARELO = (255, 255, 0)
BRANCO = (245, 245, 245)
PRETO = (20, 20, 20)
ROXO = (170, 0, 255)           # caminho final
LARANJA = (255, 140, 0)        # início
CINZA = (60, 60, 60)
TURQUESA = (64, 224, 208)

# =========================================================
# CONFIGURAÇÕES DO GRID
# =========================================================

LINHAS = 45
TAMANHO_BLOCO = LARGURA // LINHAS

# =========================================================
# CLASSE DO NÓ
# =========================================================

class No:

    def __init__(self, linha, coluna):

        self.linha = linha
        self.coluna = coluna

        self.x = linha * TAMANHO_BLOCO
        self.y = coluna * TAMANHO_BLOCO

        self.cor = BRANCO

        self.vizinhos = []

    # -----------------------------------------------------

    def get_pos(self):
        return self.linha, self.coluna

    # -----------------------------------------------------

    def fechado(self):
        return self.cor == VERMELHO

    def aberto(self):
        return self.cor == VERDE

    def barreira(self):
        return self.cor == PRETO

    def inicio(self):
        return self.cor == LARANJA

    def fim(self):
        return self.cor == AZUL

    # -----------------------------------------------------

    def resetar(self):
        self.cor = BRANCO

    def fazer_visitado(self):
        self.cor = VERMELHO

    def fazer_fronteira(self):
        self.cor = VERDE

    def fazer_barreira(self):
        self.cor = PRETO

    def fazer_inicio(self):
        self.cor = LARANJA

    def fazer_fim(self):
        self.cor = AZUL

    def fazer_caminho(self):
        self.cor = ROXO

    # -----------------------------------------------------

    def desenhar(self, janela):

        pygame.draw.rect(
            janela,
            self.cor,
            (self.x, self.y, TAMANHO_BLOCO, TAMANHO_BLOCO)
        )

    # -----------------------------------------------------
    # Atualiza vizinhos válidos
    # -----------------------------------------------------

    def atualizar_vizinhos(self, grid):

        self.vizinhos = []

        # BAIXO
        if (
            self.linha < LINHAS - 1
            and not grid[self.linha + 1][self.coluna].barreira()
        ):
            self.vizinhos.append(
                grid[self.linha + 1][self.coluna]
            )

        # CIMA
        if (
            self.linha > 0
            and not grid[self.linha - 1][self.coluna].barreira()
        ):
            self.vizinhos.append(
                grid[self.linha - 1][self.coluna]
            )

        # DIREITA
        if (
            self.coluna < LINHAS - 1
            and not grid[self.linha][self.coluna + 1].barreira()
        ):
            self.vizinhos.append(
                grid[self.linha][self.coluna + 1]
            )

        # ESQUERDA
        if (
            self.coluna > 0
            and not grid[self.linha][self.coluna - 1].barreira()
        ):
            self.vizinhos.append(
                grid[self.linha][self.coluna - 1]
            )

    # -----------------------------------------------------

    def __lt__(self, other):
        return False


# =========================================================
# HEURÍSTICA (DISTÂNCIA MANHATTAN)
# =========================================================

def heuristica(p1, p2):

    x1, y1 = p1
    x2, y2 = p2

    return abs(x1 - x2) + abs(y1 - y2)


# =========================================================
# RECONSTRUIR CAMINHO FINAL
# =========================================================

def reconstruir_caminho(caminho, atual, desenhar):

    while atual in caminho:

        atual = caminho[atual]

        if not atual.inicio():
            atual.fazer_caminho()

        desenhar()

        pygame.time.delay(25)


# =========================================================
# ALGORITMO A*
# =========================================================

def algoritmo_a_estrela(desenhar, grid, inicio, fim):

    contador = 0

    # fila de prioridade (heap)
    fila_prioridade = []

    heapq.heappush(
        fila_prioridade,
        (0, contador, inicio)
    )

    caminho = {}

    # custo G
    g_score = {
        no: float("inf")
        for linha in grid
        for no in linha
    }

    g_score[inicio] = 0

    # custo F
    f_score = {
        no: float("inf")
        for linha in grid
        for no in linha
    }

    f_score[inicio] = heuristica(
        inicio.get_pos(),
        fim.get_pos()
    )

    conjunto_aberto = {inicio}

    # =====================================================

    while fila_prioridade:

        for evento in pygame.event.get():

            if evento.type == pygame.QUIT:
                pygame.quit()

        atual = heapq.heappop(
            fila_prioridade
        )[2]

        conjunto_aberto.remove(atual)

        # -------------------------------------------------
        # Encontrou o destino
        # -------------------------------------------------

        if atual == fim:

            reconstruir_caminho(
                caminho,
                fim,
                desenhar
            )

            fim.fazer_fim()

            return True

        # -------------------------------------------------

        for vizinho in atual.vizinhos:

            custo_temporario = g_score[atual] + 1

            if custo_temporario < g_score[vizinho]:

                caminho[vizinho] = atual

                g_score[vizinho] = custo_temporario

                f_score[vizinho] = (
                    custo_temporario
                    + heuristica(
                        vizinho.get_pos(),
                        fim.get_pos()
                    )
                )

                if vizinho not in conjunto_aberto:

                    contador += 1

                    heapq.heappush(
                        fila_prioridade,
                        (
                            f_score[vizinho],
                            contador,
                            vizinho
                        )
                    )

                    conjunto_aberto.add(vizinho)

                    vizinho.fazer_fronteira()

        desenhar()

        if atual != inicio:
            atual.fazer_visitado()

    return False


# =========================================================
# CRIAR GRID
# =========================================================

def criar_grid():

    grid = []

    for i in range(LINHAS):

        grid.append([])

        for j in range(LINHAS):

            no = No(i, j)

            grid[i].append(no)

    return grid


# =========================================================
# DESENHAR LINHAS
# =========================================================

def desenhar_grade(janela):

    for i in range(LINHAS):

        pygame.draw.line(
            janela,
            CINZA,
            (0, i * TAMANHO_BLOCO),
            (LARGURA, i * TAMANHO_BLOCO)
        )

    for j in range(LINHAS):

        pygame.draw.line(
            janela,
            CINZA,
            (j * TAMANHO_BLOCO, 0),
            (j * TAMANHO_BLOCO, LARGURA)
        )


# =========================================================
# DESENHAR TELA
# =========================================================

def desenhar(janela, grid):

    janela.fill(BRANCO)

    for linha in grid:

        for no in linha:

            no.desenhar(janela)

    desenhar_grade(janela)

    pygame.display.update()


# =========================================================
# PEGAR POSIÇÃO DO MOUSE
# =========================================================

def pegar_pos_mouse(pos):

    y, x = pos

    linha = y // TAMANHO_BLOCO
    coluna = x // TAMANHO_BLOCO

    return linha, coluna


# =========================================================
# FUNÇÃO PRINCIPAL
# =========================================================

def main():

    grid = criar_grid()

    inicio = None
    fim = None

    rodando = True

    while rodando:

        desenhar(JANELA, grid)

        # =================================================
        # EVENTOS
        # =================================================

        for evento in pygame.event.get():

            # ---------------------------------------------
            # FECHAR
            # ---------------------------------------------

            if evento.type == pygame.QUIT:
                rodando = False

            # ---------------------------------------------
            # CLIQUE ESQUERDO
            # ---------------------------------------------

            if pygame.mouse.get_pressed()[0]:

                pos = pygame.mouse.get_pos()

                linha, coluna = pegar_pos_mouse(pos)

                no = grid[linha][coluna]

                # definir início
                if not inicio and no != fim:

                    inicio = no
                    inicio.fazer_inicio()

                # definir fim
                elif not fim and no != inicio:

                    fim = no
                    fim.fazer_fim()

                # desenhar paredes
                elif no != fim and no != inicio:

                    no.fazer_barreira()

            # ---------------------------------------------
            # CLIQUE DIREITO
            # ---------------------------------------------

            elif pygame.mouse.get_pressed()[2]:

                pos = pygame.mouse.get_pos()

                linha, coluna = pegar_pos_mouse(pos)

                no = grid[linha][coluna]

                no.resetar()

                if no == inicio:
                    inicio = None

                elif no == fim:
                    fim = None

            # ---------------------------------------------
            # TECLAS
            # ---------------------------------------------

            if evento.type == pygame.KEYDOWN:

                # iniciar algoritmo
                if (
                    evento.key == pygame.K_SPACE
                    and inicio
                    and fim
                ):

                    for linha in grid:

                        for no in linha:

                            no.atualizar_vizinhos(grid)

                    algoritmo_a_estrela(
                        lambda: desenhar(JANELA, grid),
                        grid,
                        inicio,
                        fim
                    )

                # limpar mapa
                if evento.key == pygame.K_c:

                    inicio = None
                    fim = None

                    grid = criar_grid()

    pygame.quit()


# =========================================================
# EXECUTAR
# =========================================================

main()
