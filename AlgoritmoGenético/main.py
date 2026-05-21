import pygame
import random
import math

# =========================================================
# INICIALIZAÇÃO
# =========================================================

pygame.init()

LARGURA = 1200
ALTURA = 800

TELA = pygame.display.set_mode((LARGURA, ALTURA))

pygame.display.set_caption(
    "Algoritmo Genético - Evolução de Foguetes"
)

RELOGIO = pygame.time.Clock()

FONTE = pygame.font.SysFont("consolas", 22)

# =========================================================
# CORES
# =========================================================

PRETO = (10, 10, 20)
BRANCO = (240, 240, 240)
AZUL = (0, 180, 255)
VERMELHO = (255, 80, 80)
VERDE = (0, 255, 120)
AMARELO = (255, 255, 0)
ROXO = (180, 0, 255)
CINZA = (70, 70, 90)

# =========================================================
# CONFIGURAÇÕES GENÉTICAS
# =========================================================

POPULACAO = 150

TEMPO_VIDA = 420

MUTACAO = 0.03

geracao = 1

# =========================================================
# ALVO
# =========================================================

ALVO_X = LARGURA // 2
ALVO_Y = 120

# =========================================================
# OBSTÁCULOS
# =========================================================

OBSTACULOS = [
    pygame.Rect(250, 300, 700, 25),
    pygame.Rect(0, 520, 600, 25)
]

# =========================================================
# DNA
# =========================================================

class DNA:

    def __init__(self):

        self.genes = []

        for _ in range(TEMPO_VIDA):

            angulo = random.uniform(0, 2 * math.pi)

            vetor = pygame.Vector2(
                math.cos(angulo),
                math.sin(angulo)
            )

            vetor.scale_to_length(0.7)

            self.genes.append(vetor)

    # -----------------------------------------------------

    def crossover(self, parceiro):

        filho = DNA()

        ponto = random.randint(0, TEMPO_VIDA - 1)

        for i in range(TEMPO_VIDA):

            if i < ponto:
                filho.genes[i] = self.genes[i]

            else:
                filho.genes[i] = parceiro.genes[i]

        return filho

    # -----------------------------------------------------

    def mutacao(self):

        for i in range(TEMPO_VIDA):

            if random.random() < MUTACAO:

                angulo = random.uniform(0, 2 * math.pi)

                vetor = pygame.Vector2(
                    math.cos(angulo),
                    math.sin(angulo)
                )

                vetor.scale_to_length(0.7)

                self.genes[i] = vetor

# =========================================================
# FOGUETE
# =========================================================

class Foguete:

    def __init__(self, dna=None):

        self.pos = pygame.Vector2(
            LARGURA // 2,
            ALTURA - 60
        )

        self.vel = pygame.Vector2(0, 0)

        self.acc = pygame.Vector2(0, 0)

        self.dna = dna if dna else DNA()

        self.completou = False

        self.bateu = False

        self.fitness = 0

    # -----------------------------------------------------

    def aplicar_forca(self, forca):

        self.acc += forca

    # -----------------------------------------------------

    def atualizar(self, contador):

        distancia = math.dist(
            (self.pos.x, self.pos.y),
            (ALVO_X, ALVO_Y)
        )

        # chegou no alvo
        if distancia < 20:

            self.completou = True

            self.pos.x = ALVO_X
            self.pos.y = ALVO_Y

        # colisão com bordas
        if (
            self.pos.x < 0
            or self.pos.x > LARGURA
            or self.pos.y < 0
            or self.pos.y > ALTURA
        ):

            self.bateu = True

        # colisão com obstáculos
        for obstaculo in OBSTACULOS:

            if obstaculo.collidepoint(
                self.pos.x,
                self.pos.y
            ):

                self.bateu = True

        # movimentação
        if not self.completou and not self.bateu:

            self.aplicar_forca(
                self.dna.genes[contador]
            )

            self.vel += self.acc

            if self.vel.length() > 7:
                self.vel.scale_to_length(7)

            self.pos += self.vel

            self.acc *= 0

    # -----------------------------------------------------

    def calcular_fitness(self):

        distancia = math.dist(
            (self.pos.x, self.pos.y),
            (ALVO_X, ALVO_Y)
        )

        self.fitness = 1 / (distancia + 1)

        # recompensa muito maior
        if self.completou:
            self.fitness *= 60

        # punição menor
        if self.bateu:
            self.fitness *= 0.5

    # -----------------------------------------------------

    def desenhar(self):

        angulo = math.degrees(
            math.atan2(
                -self.vel.y,
                self.vel.x
            )
        )

        superficie = pygame.Surface(
            (30, 10),
            pygame.SRCALPHA
        )

        pygame.draw.rect(
            superficie,
            BRANCO,
            (0, 0, 30, 10),
            border_radius=4
        )

        rotacionado = pygame.transform.rotate(
            superficie,
            angulo
        )

        ret = rotacionado.get_rect(
            center=(self.pos.x, self.pos.y)
        )

        TELA.blit(rotacionado, ret)

# =========================================================
# POPULAÇÃO
# =========================================================

class Populacao:

    def __init__(self):

        self.foguetes = []

        for _ in range(POPULACAO):

            self.foguetes.append(Foguete())

        self.mating_pool = []

    # -----------------------------------------------------

    def atualizar(self, contador):

        for foguete in self.foguetes:

            foguete.atualizar(contador)

    # -----------------------------------------------------

    def desenhar(self):

        for foguete in self.foguetes:

            foguete.desenhar()

    # -----------------------------------------------------

    def avaliar(self):

        max_fitness = 0

        for foguete in self.foguetes:

            foguete.calcular_fitness()

            if foguete.fitness > max_fitness:

                max_fitness = foguete.fitness

        self.mating_pool = []

        for foguete in self.foguetes:

            foguete.fitness /= max_fitness

            n = int(foguete.fitness * 100)

            for _ in range(n):

                self.mating_pool.append(foguete)

    # -----------------------------------------------------

    def selecao(self):

        nova_populacao = []

        for _ in range(POPULACAO):

            pai = random.choice(self.mating_pool)

            mae = random.choice(self.mating_pool)

            filho_dna = pai.dna.crossover(mae.dna)

            filho_dna.mutacao()

            nova_populacao.append(
                Foguete(filho_dna)
            )

        self.foguetes = nova_populacao

# =========================================================
# DESENHAR INTERFACE
# =========================================================

def desenhar_interface(contador):

    TELA.fill(PRETO)

    # alvo
    pygame.draw.circle(
        TELA,
        VERDE,
        (ALVO_X, ALVO_Y),
        24
    )

    pygame.draw.circle(
        TELA,
        AMARELO,
        (ALVO_X, ALVO_Y),
        12
    )

    # obstáculos
    for obstaculo in OBSTACULOS:

        pygame.draw.rect(
            TELA,
            CINZA,
            obstaculo,
            border_radius=8
        )

    populacao.desenhar()

    # textos
    texto1 = FONTE.render(
        f"Geração: {geracao}",
        True,
        BRANCO
    )

    texto2 = FONTE.render(
        f"Passo: {contador}/{TEMPO_VIDA}",
        True,
        BRANCO
    )

    texto3 = FONTE.render(
        "Algoritmo Genético - Evolução Artificial",
        True,
        AZUL
    )

    TELA.blit(texto1, (20, 20))
    TELA.blit(texto2, (20, 50))
    TELA.blit(texto3, (20, 80))

    pygame.display.update()

# =========================================================
# MAIN
# =========================================================

populacao = Populacao()

contador = 0

rodando = True

while rodando:

    RELOGIO.tick(60)

    # -----------------------------------------------------

    for evento in pygame.event.get():

        if evento.type == pygame.QUIT:

            rodando = False

    # -----------------------------------------------------

    populacao.atualizar(contador)

    desenhar_interface(contador)

    contador += 1

    # -----------------------------------------------------
    # NOVA GERAÇÃO
    # -----------------------------------------------------

    if contador >= TEMPO_VIDA:

        populacao.avaliar()

        populacao.selecao()

        contador = 0

        geracao += 1

pygame.quit()