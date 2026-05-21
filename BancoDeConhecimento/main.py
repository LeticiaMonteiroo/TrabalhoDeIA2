import pygame
import random



pygame.init()

LARGURA = 1200
ALTURA = 800

TELA = pygame.display.set_mode((LARGURA, ALTURA))

pygame.display.set_caption(
    "Banco de Conhecimento - Sistema Especialista Médico"
)

RELOGIO = pygame.time.Clock()



FONTE = pygame.font.SysFont("consolas", 24)
FONTE_TITULO = pygame.font.SysFont("consolas", 34)
FONTE_RESULTADO = pygame.font.SysFont("consolas", 28)



PRETO = (18, 18, 25)
BRANCO = (245, 245, 245)
AZUL = (0, 180, 255)
VERDE = (0, 255, 140)
VERMELHO = (255, 80, 80)
ROXO = (170, 0, 255)
AMARELO = (255, 255, 0)
CINZA = (70, 70, 90)


sintomas = [

    "Febre",
    "Tosse",
    "Dor de Cabeca",
    "Fadiga",
    "Dor no Corpo",
    "Falta de Ar",
    "Espirros",
    "Dor de Garganta"

]


regras = {

    "Gripe": {
        "Febre",
        "Tosse",
        "Dor no Corpo",
        "Fadiga"
    },

    "COVID-19": {
        "Febre",
        "Tosse",
        "Falta de Ar",
        "Fadiga"
    },

    "Resfriado": {
        "Espirros",
        "Tosse",
        "Dor de Garganta"
    },

    "Enxaqueca": {
        "Dor de Cabeca",
        "Fadiga"
    }

}

class Botao:

    def __init__(self, x, y, largura, altura, texto):

        self.rect = pygame.Rect(
            x,
            y,
            largura,
            altura
        )

        self.texto = texto

        self.ativo = False

    # -----------------------------------------------------

    def desenhar(self):

        cor = CINZA

        if self.ativo:
            cor = VERDE

        pygame.draw.rect(
            TELA,
            cor,
            self.rect,
            border_radius=12
        )

        pygame.draw.rect(
            TELA,
            BRANCO,
            self.rect,
            2,
            border_radius=12
        )

        texto = FONTE.render(
            self.texto,
            True,
            BRANCO
        )

        TELA.blit(
            texto,
            (
                self.rect.x + 15,
                self.rect.y + 12
            )
        )

# =========================================================
# CRIAR BOTÕES
# =========================================================

botoes = []

y = 150

for sintoma in sintomas:

    botao = Botao(
        80,
        y,
        280,
        55,
        sintoma
    )

    botoes.append(botao)

    y += 75

# =========================================================
# SISTEMA ESPECIALISTA
# =========================================================

def diagnosticar():

    sintomas_ativos = set()

    for botao in botoes:

        if botao.ativo:

            sintomas_ativos.add(botao.texto)

    melhor_doenca = None

    melhor_pontuacao = 0

    # -----------------------------------------------------
    # MOTOR DE INFERÊNCIA
    # -----------------------------------------------------

    for doenca, sintomas_doenca in regras.items():

        pontos = len(
            sintomas_ativos.intersection(
                sintomas_doenca
            )
        )

        if pontos > melhor_pontuacao:

            melhor_pontuacao = pontos

            melhor_doenca = doenca

    return melhor_doenca, melhor_pontuacao

# =========================================================
# DESENHAR INTERFACE
# =========================================================

def desenhar(resultado):

    TELA.fill(PRETO)

    # -----------------------------------------------------
    # TÍTULO
    # -----------------------------------------------------

    titulo = FONTE_TITULO.render(

        "Sistema Especialista Medico",

        True,

        AZUL

    )

    TELA.blit(titulo, (350, 40))

    # -----------------------------------------------------
    # SUBTÍTULO
    # -----------------------------------------------------

    subtitulo = FONTE.render(

        "Selecione os sintomas para obter um diagnostico:",

        True,

        BRANCO

    )

    TELA.blit(subtitulo, (80, 100))

    # -----------------------------------------------------
    # BOTÕES
    # -----------------------------------------------------

    for botao in botoes:

        botao.desenhar()

    # -----------------------------------------------------
    # ÁREA RESULTADO
    # -----------------------------------------------------

    pygame.draw.rect(

        TELA,

        CINZA,

        (500, 180, 580, 350),

        border_radius=20

    )

    pygame.draw.rect(

        TELA,

        BRANCO,

        (500, 180, 580, 350),

        3,

        border_radius=20

    )

    texto_resultado = FONTE_RESULTADO.render(

        "Diagnostico da IA:",

        True,

        AMARELO

    )

    TELA.blit(texto_resultado, (560, 230))

    # -----------------------------------------------------
    # RESULTADO
    # -----------------------------------------------------

    if resultado:

        doenca, pontos = resultado

        texto_doenca = FONTE_RESULTADO.render(

            f"{doenca}",

            True,

            VERDE

        )

        texto_pontos = FONTE.render(

            f"Compatibilidade: {pontos} sintomas",

            True,

            BRANCO

        )

        explicacao = FONTE.render(

            "Inferencia baseada em regras.",

            True,

            ROXO

        )

        TELA.blit(texto_doenca, (650, 320))
        TELA.blit(texto_pontos, (590, 390))
        TELA.blit(explicacao, (560, 460))

    # -----------------------------------------------------
    # INSTRUÇÕES
    # -----------------------------------------------------

    instrucoes = FONTE.render(

        "ENTER = Diagnosticar | R = Resetar",

        True,

        BRANCO

    )

    TELA.blit(instrucoes, (380, 720))

    pygame.display.update()

# =========================================================
# MAIN
# =========================================================

resultado = None

rodando = True

while rodando:

    RELOGIO.tick(60)

    # -----------------------------------------------------

    for evento in pygame.event.get():

        # fechar
        if evento.type == pygame.QUIT:

            rodando = False

        # -------------------------------------------------
        # CLIQUE MOUSE
        # -------------------------------------------------

        if evento.type == pygame.MOUSEBUTTONDOWN:

            mouse = pygame.mouse.get_pos()

            for botao in botoes:

                if botao.rect.collidepoint(mouse):

                    botao.ativo = not botao.ativo

        # -------------------------------------------------
        # TECLADO
        # -------------------------------------------------

        if evento.type == pygame.KEYDOWN:

            # diagnosticar
            if evento.key == pygame.K_RETURN:

                resultado = diagnosticar()

            # resetar
            if evento.key == pygame.K_r:

                resultado = None

                for botao in botoes:

                    botao.ativo = False

    desenhar(resultado)

pygame.quit()