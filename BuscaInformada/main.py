import pygame
import heapq

# Inicialização
pygame.init()

LARGURA = 600
JANELA = pygame.display.set_mode((LARGURA, LARGURA))
pygame.display.set_caption("Busca Informada - A*")

# Cores
VERMELHO = (255, 0, 0)
VERDE = (0, 255, 0)
AZUL = (0, 255, 255)
AMARELO = (255, 255, 0)
BRANCO = (255, 255, 255)
PRETO = (0, 0, 0)
ROXO = (128, 0, 128)
LARANJA = (255, 165, 0)
CINZA = (128, 128, 128)

LINHAS = 20
TAMANHO = LARGURA // LINHAS

class No:
    def __init__(self, linha, coluna):
        self.linha = linha
        self.coluna = coluna
        self.x = linha * TAMANHO
        self.y = coluna * TAMANHO
        self.cor = BRANCO
        self.vizinhos = []

    def get_pos(self):
        return self.linha, self.coluna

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

    def resetar(self):
        self.cor = BRANCO

    def fazer_inicio(self):
        self.cor = LARANJA

    def fazer_fechado(self):
        self.cor = VERMELHO

    def fazer_aberto(self):
        self.cor = VERDE

    def fazer_barreira(self):
        self.cor = PRETO

    def fazer_fim(self):
        self.cor = AZUL

    def fazer_caminho(self):
        self.cor = ROXO

    def desenhar(self, janela):
        pygame.draw.rect(
            janela,
            self.cor,
            (self.x, self.y, TAMANHO, TAMANHO)
        )

    def atualizar_vizinhos(self, grid):
        self.vizinhos = []

        if self.linha < LINHAS - 1 and not grid[self.linha + 1][self.coluna].barreira():
            self.vizinhos.append(grid[self.linha + 1][self.coluna])

        if self.linha > 0 and not grid[self.linha - 1][self.coluna].barreira():
            self.vizinhos.append(grid[self.linha - 1][self.coluna])

        if self.coluna < LINHAS - 1 and not grid[self.linha][self.coluna + 1].barreira():
            self.vizinhos.append(grid[self.linha][self.coluna + 1])

        if self.coluna > 0 and not grid[self.linha][self.coluna - 1].barreira():
            self.vizinhos.append(grid[self.linha][self.coluna - 1])

    def __lt__(self, other):
        return False

def heuristica(p1, p2):
    x1, y1 = p1
    x2, y2 = p2
    return abs(x1 - x2) + abs(y1 - y2)

def reconstruir(caminho, atual, desenhar):
    while atual in caminho:
        atual = caminho[atual]
        atual.fazer_caminho()
        desenhar()

def algoritmo(desenhar, grid, inicio, fim):
    contador = 0
    conjunto = []
    heapq.heappush(conjunto, (0, contador, inicio))

    caminho = {}

    g = {no: float("inf") for linha in grid for no in linha}
    g[inicio] = 0

    f = {no: float("inf") for linha in grid for no in linha}
    f[inicio] = heuristica(inicio.get_pos(), fim.get_pos())

    aberto_hash = {inicio}

    while conjunto:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()

        atual = heapq.heappop(conjunto)[2]
        aberto_hash.remove(atual)

        if atual == fim:
            reconstruir(caminho, fim, desenhar)
            fim.fazer_fim()
            return True

        for vizinho in atual.vizinhos:
            temp_g = g[atual] + 1

            if temp_g < g[vizinho]:
                caminho[vizinho] = atual
                g[vizinho] = temp_g
                f[vizinho] = temp_g + heuristica(
                    vizinho.get_pos(),
                    fim.get_pos()
                )

                if vizinho not in aberto_hash:
                    contador += 1
                    heapq.heappush(
                        conjunto,
                        (f[vizinho], contador, vizinho)
                    )
                    aberto_hash.add(vizinho)
                    vizinho.fazer_aberto()

        desenhar()

        if atual != inicio:
            atual.fazer_fechado()

    return False

def criar_grid():
    grid = []

    for i in range(LINHAS):
        grid.append([])

        for j in range(LINHAS):
            no = No(i, j)
            grid[i].append(no)

    return grid

def desenhar_grid(janela):
    for i in range(LINHAS):
        pygame.draw.line(janela, CINZA, (0, i * TAMANHO), (LARGURA, i * TAMANHO))

    for j in range(LINHAS):
        pygame.draw.line(janela, CINZA, (j * TAMANHO, 0), (j * TAMANHO, LARGURA))

def desenhar(janela, grid):
    janela.fill(BRANCO)

    for linha in grid:
        for no in linha:
            no.desenhar(janela)

    desenhar_grid(janela)
    pygame.display.update()

def pegar_click(pos):
    y, x = pos
    linha = y // TAMANHO
    coluna = x // TAMANHO
    return linha, coluna

def main():
    grid = criar_grid()

    inicio = None
    fim = None

    rodando = True

    while rodando:
        desenhar(JANELA, grid)

        for evento in pygame.event.get():

            if evento.type == pygame.QUIT:
                rodando = False

            if pygame.mouse.get_pressed()[0]:
                pos = pygame.mouse.get_pos()
                linha, coluna = pegar_click(pos)
                no = grid[linha][coluna]

                if not inicio and no != fim:
                    inicio = no
                    inicio.fazer_inicio()

                elif not fim and no != inicio:
                    fim = no
                    fim.fazer_fim()

                elif no != fim and no != inicio:
                    no.fazer_barreira()

            if pygame.mouse.get_pressed()[2]:
                pos = pygame.mouse.get_pos()
                linha, coluna = pegar_click(pos)
                no = grid[linha][coluna]
                no.resetar()

                if no == inicio:
                    inicio = None

                elif no == fim:
                    fim = None

            if evento.type == pygame.KEYDOWN:

                if evento.key == pygame.K_SPACE and inicio and fim:

                    for linha in grid:
                        for no in linha:
                            no.atualizar_vizinhos(grid)

                    algoritmo(
                        lambda: desenhar(JANELA, grid),
                        grid,
                        inicio,
                        fim
                    )

                if evento.key == pygame.K_c:
                    inicio = None
                    fim = None
                    grid = criar_grid()

    pygame.quit()

main()