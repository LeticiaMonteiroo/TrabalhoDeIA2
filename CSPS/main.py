import pygame
import random
import copy

# =========================================================
# INICIALIZAÇÃO
# =========================================================

pygame.init()

LARGURA = 900
ALTURA = 900

TELA = pygame.display.set_mode((LARGURA, ALTURA))

pygame.display.set_caption(
    "CSP - Sudoku Inteligente com Backtracking"
)

RELOGIO = pygame.time.Clock()

FONTE_NUMERO = pygame.font.SysFont("consolas", 38)
FONTE_TITULO = pygame.font.SysFont("consolas", 26)

# =========================================================
# CORES
# =========================================================

PRETO = (20, 20, 20)
BRANCO = (245, 245, 245)
AZUL = (0, 180, 255)
VERDE = (0, 255, 140)
VERMELHO = (255, 80, 80)
ROXO = (170, 0, 255)
AMARELO = (255, 255, 0)
CINZA = (180, 180, 180)

# =========================================================
# CONFIGURAÇÕES
# =========================================================

GRID = 9

TAMANHO = 80

OFFSET_X = 90
OFFSET_Y = 100

# =========================================================
# TABULEIRO INICIAL
# =========================================================

tabuleiro = [

    [5, 3, 0, 0, 7, 0, 0, 0, 0],
    [6, 0, 0, 1, 9, 5, 0, 0, 0],
    [0, 9, 8, 0, 0, 0, 0, 6, 0],

    [8, 0, 0, 0, 6, 0, 0, 0, 3],
    [4, 0, 0, 8, 0, 3, 0, 0, 1],
    [7, 0, 0, 0, 2, 0, 0, 0, 6],

    [0, 6, 0, 0, 0, 0, 2, 8, 0],
    [0, 0, 0, 4, 1, 9, 0, 0, 5],
    [0, 0, 0, 0, 8, 0, 0, 7, 9]
]

tabuleiro_original = copy.deepcopy(tabuleiro)

# =========================================================
# DESENHAR GRID
# =========================================================

def desenhar():

    TELA.fill(BRANCO)

    # ---------------------------------------------
    # TÍTULO
    # ---------------------------------------------

    titulo = FONTE_TITULO.render(
        "CSP - Sudoku com Backtracking",
        True,
        AZUL
    )

    TELA.blit(titulo, (250, 30))

    # ---------------------------------------------
    # NÚMEROS
    # ---------------------------------------------

    for linha in range(GRID):

        for coluna in range(GRID):

            numero = tabuleiro[linha][coluna]

            if numero != 0:

                cor = PRETO

                if tabuleiro_original[linha][coluna] == 0:
                    cor = ROXO

                texto = FONTE_NUMERO.render(
                    str(numero),
                    True,
                    cor
                )

                TELA.blit(
                    texto,
                    (
                        OFFSET_X + coluna * TAMANHO + 28,
                        OFFSET_Y + linha * TAMANHO + 18
                    )
                )

    # ---------------------------------------------
    # LINHAS
    # ---------------------------------------------

    for i in range(GRID + 1):

        grossura = 1

        if i % 3 == 0:
            grossura = 4

        pygame.draw.line(
            TELA,
            PRETO,
            (
                OFFSET_X,
                OFFSET_Y + i * TAMANHO
            ),
            (
                OFFSET_X + GRID * TAMANHO,
                OFFSET_Y + i * TAMANHO
            ),
            grossura
        )

        pygame.draw.line(
            TELA,
            PRETO,
            (
                OFFSET_X + i * TAMANHO,
                OFFSET_Y
            ),
            (
                OFFSET_X + i * TAMANHO,
                OFFSET_Y + GRID * TAMANHO
            ),
            grossura
        )

    pygame.display.update()

# =========================================================
# DESTACAR CÉLULA
# =========================================================

def destacar(linha, coluna, cor):

    pygame.draw.rect(

        TELA,

        cor,

        (
            OFFSET_X + coluna * TAMANHO,
            OFFSET_Y + linha * TAMANHO,
            TAMANHO,
            TAMANHO
        ),

        5
    )

# =========================================================
# ENCONTRAR ESPAÇO VAZIO
# =========================================================

def encontrar_vazio():

    for linha in range(GRID):

        for coluna in range(GRID):

            if tabuleiro[linha][coluna] == 0:

                return linha, coluna

    return None

# =========================================================
# VERIFICAR SE É VÁLIDO
# =========================================================

def valido(numero, posicao):

    linha, coluna = posicao

    # ---------------------------------------------
    # LINHA
    # ---------------------------------------------

    for i in range(GRID):

        if (
            tabuleiro[linha][i] == numero
            and coluna != i
        ):

            return False

    # ---------------------------------------------
    # COLUNA
    # ---------------------------------------------

    for i in range(GRID):

        if (
            tabuleiro[i][coluna] == numero
            and linha != i
        ):

            return False

    # ---------------------------------------------
    # QUADRANTE 3x3
    # ---------------------------------------------

    caixa_x = coluna // 3
    caixa_y = linha // 3

    for i in range(caixa_y * 3, caixa_y * 3 + 3):

        for j in range(caixa_x * 3, caixa_x * 3 + 3):

            if (
                tabuleiro[i][j] == numero
                and (i, j) != posicao
            ):

                return False

    return True

# =========================================================
# BACKTRACKING VISUAL
# =========================================================

def resolver():

    for evento in pygame.event.get():

        if evento.type == pygame.QUIT:

            pygame.quit()

    vazio = encontrar_vazio()

    # -----------------------------------------------------
    # TERMINOU
    # -----------------------------------------------------

    if not vazio:

        return True

    linha, coluna = vazio

    # -----------------------------------------------------
    # TESTAR NÚMEROS
    # -----------------------------------------------------

    for numero in range(1, 10):

        if valido(numero, (linha, coluna)):

            tabuleiro[linha][coluna] = numero

            desenhar()

            destacar(linha, coluna, VERDE)

            pygame.display.update()

            pygame.time.delay(40)

            # ---------------------------------------------
            # RECURSÃO
            # ---------------------------------------------

            if resolver():

                return True

            # ---------------------------------------------
            # BACKTRACK
            # ---------------------------------------------

            tabuleiro[linha][coluna] = 0

            desenhar()

            destacar(linha, coluna, VERMELHO)

            pygame.display.update()

            pygame.time.delay(40)

    return False

# =========================================================
# LOOP PRINCIPAL
# =========================================================

rodando = True

algoritmo_iniciado = False

while rodando:

    RELOGIO.tick(60)

    desenhar()

    # -----------------------------------------------------

    for evento in pygame.event.get():

        if evento.type == pygame.QUIT:

            rodando = False

        # ---------------------------------------------
        # ESPAÇO = INICIAR
        # ---------------------------------------------

        if evento.type == pygame.KEYDOWN:

            if (
                evento.key == pygame.K_SPACE
                and not algoritmo_iniciado
            ):

                algoritmo_iniciado = True

                resolver()

            # -----------------------------------------
            # R = RESETAR
            # -----------------------------------------

            if evento.key == pygame.K_r:

                tabuleiro = copy.deepcopy(
                    tabuleiro_original
                )

                algoritmo_iniciado = False

pygame.quit()