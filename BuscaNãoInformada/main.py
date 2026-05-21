import pygame
from collections import deque
import random

pygame.init()



LARGURA = 800
ALTURA = 800

TELA = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Busca Não Informada - Resgate Espacial BFS")

LINHAS = 25
COLUNAS = 25

TAMANHO = LARGURA // COLUNAS

FONTE = pygame.font.SysFont("consolas", 24)

# ---------------- CORES ----------------

PRETO = (10, 10, 20)
BRANCO = (240, 240, 240)
AZUL = (0, 180, 255)
VERDE = (0, 255, 120)
VERMELHO = (255, 80, 80)
ROXO = (170, 0, 255)
AMARELO = (255, 230, 0)
CINZA = (40, 40, 60)
LARANJA = (255, 140, 0)



class Celula:
    def __init__(self, linha, coluna):
        self.linha = linha
        self.coluna = coluna
        self.x = coluna * TAMANHO
        self.y = linha * TAMANHO

        self.cor = PRETO
        self.vizinhos = []

    def desenhar(self):
        pygame.draw.rect(
            TELA,
            self.cor,
            (self.x, self.y, TAMANHO, TAMANHO)
        )

    def adicionar_vizinhos(self, grid):

        self.vizinhos = []

        
        if self.linha < LINHAS - 1:
            vizinho = grid[self.linha + 1][self.coluna]
            if vizinho.cor != CINZA:
                self.vizinhos.append(vizinho)

        
        if self.linha > 0:
            vizinho = grid[self.linha - 1][self.coluna]
            if vizinho.cor != CINZA:
                self.vizinhos.append(vizinho)

        
        if self.coluna < COLUNAS - 1:
            vizinho = grid[self.linha][self.coluna + 1]
            if vizinho.cor != CINZA:
                self.vizinhos.append(vizinho)

    
        if self.coluna > 0:
            vizinho = grid[self.linha][self.coluna - 1]
            if vizinho.cor != CINZA:
                self.vizinhos.append(vizinho)



def criar_grid():
    grid = []

    for linha in range(LINHAS):

        grid.append([])

        for coluna in range(COLUNAS):

            celula = Celula(linha, coluna)

            
            if random.random() < 0.23:
                celula.cor = CINZA

            grid[linha].append(celula)

    return grid



def desenhar_grid():

    TELA.fill(PRETO)

    for linha in grid:
        for celula in linha:
            celula.desenhar()

    for i in range(LINHAS):
        pygame.draw.line(
            TELA,
            (25, 25, 45),
            (0, i * TAMANHO),
            (LARGURA, i * TAMANHO)
        )

    for j in range(COLUNAS):
        pygame.draw.line(
            TELA,
            (25, 25, 45),
            (j * TAMANHO, 0),
            (j * TAMANHO, ALTURA)
        )

    texto = FONTE.render(
        "BFS - Resgate Espacial",
        True,
        BRANCO
    )

    TELA.blit(texto, (10, 10))

    pygame.display.update()


def reconstruir_caminho(pais, atual):

    while atual in pais:

        atual = pais[atual]

        if atual != inicio:
            atual.cor = ROXO

        desenhar_grid()
        pygame.time.delay(40)



def bfs():

    fila = deque()

    fila.append(inicio)

    visitados = set()

    visitados.add(inicio)

    pais = {}

    while fila:

        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()

        atual = fila.popleft()

        if atual == fim:

            reconstruir_caminho(pais, fim)

            fim.cor = AMARELO

            return True

        for vizinho in atual.vizinhos:

            if vizinho not in visitados:

                pais[vizinho] = atual

                visitados.add(vizinho)

                fila.append(vizinho)

                if vizinho != fim:
                    vizinho.cor = AZUL

        if atual != inicio:
            atual.cor = VERDE

        desenhar_grid()

        pygame.time.delay(25)

    return False



grid = criar_grid()

inicio = grid[1][1]
fim = grid[LINHAS - 2][COLUNAS - 2]

inicio.cor = LARANJA
fim.cor = AMARELO


inicio.cor = LARANJA
fim.cor = AMARELO

for linha in grid:
    for celula in linha:
        celula.adicionar_vizinhos(grid)

rodando = True

algoritmo_iniciado = False

while rodando:

    desenhar_grid()

    for evento in pygame.event.get():

        if evento.type == pygame.QUIT:
            rodando = False

        if evento.type == pygame.KEYDOWN:

            
            if evento.key == pygame.K_SPACE and not algoritmo_iniciado:

                algoritmo_iniciado = True

                bfs()

            
            if evento.key == pygame.K_r:

                grid = criar_grid()

                inicio = grid[1][1]
                fim = grid[LINHAS - 2][COLUNAS - 2]

                inicio.cor = LARANJA
                fim.cor = AMARELO

                for linha in grid:
                    for celula in linha:
                        celula.adicionar_vizinhos(grid)

                algoritmo_iniciado = False

pygame.quit()