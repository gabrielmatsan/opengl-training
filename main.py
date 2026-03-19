import pygame
from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLU import *
import math

# Configurações da janela
LARGURA = 1000
ALTURA = 700

# # Código Morse
MORSE = {
    'A': '.-',    'B': '-...',  'C': '-.-.', 'D': '-..',   'E': '.',    'F': '..-.',
    'G': '--.',   'H': '....',  'I': '..',   'J': '.---',  'K': '-.-',  'L': '.-..',
    'M': '--',    'N': '-.',    'O': '---',  'P': '.--.',  'Q': '--.-', 'R': '.-.',
    'S': '...',   'T': '-',     'U': '..-',  'V': '...-',  'W': '.--',  'X': '-..-',
    'Y': '-.--',  'Z': '--..',
    '0': '-----', '1': '.----', '2': '..---','3': '...--', '4': '....-', '5': '.....',
    '6': '-....', '7': '--...', '8': '---..','9': '----.'
}

ESTRELAS_VIRGEM = {
    'Spica': (0.5, 0.15),
    'Zavijava': (0.25, 0.55),
    'Porrima': (0.45, 0.45),
    'Auva': (0.55, 0.55),
    'Vindemiatrix': (0.7, 0.7),
    'Heze': (0.6, 0.35),
    'Zaniah': (0.35, 0.5),
    'Syrma': (0.65, 0.25),
    'Khambalia': (0.55, 0.2),
    'Rijl al Awwa': (0.4, 0.6),
    'Theta': (0.3, 0.4),
}

CONEXOES_VIRGEM = [
    ('Spica', 'Heze'),
    ('Heze', 'Porrima'),
    ('Porrima', 'Auva'),
    ('Auva', 'Vindemiatrix'),
    ('Porrima', 'Zaniah'),
    ('Zaniah', 'Zavijava'),
    ('Zaniah', 'Theta'),
    ('Heze', 'Syrma'),
    ('Syrma', 'Khambalia'),
    ('Khambalia', 'Spica'),
    ('Auva', 'Rijl al Awwa'),
]

BRILHO_ESTRELAS = {
    'Spica': 8.0,
    'Zavijava': 4.0,
    'Porrima': 5.0,
    'Auva': 4.0,
    'Vindemiatrix': 5.0,
    'Heze': 4.0,
    'Zaniah': 3.5,
    'Syrma': 3.5,
    'Khambalia': 3.0,
    'Rijl al Awwa': 3.5,
    'Theta': 3.0,
}


def  converter_para_morse(texto):
    resultado = []
    for char in texto.upper():
        if char in MORSE:
            resultado.append((char, MORSE[char]))

    return resultado


# # opengnl config -> Declaro que usei IA generativa para configurar o OpenGL
def inicializar_opengl():
    glClearColor(0.02, 0.02, 0.08, 1.0)  # Fundo azul
    glEnable(GL_POINT_SMOOTH) # Anti-aliasing para pontos
    glEnable(GL_LINE_SMOOTH) # Anti-aliasing para linhas
    glEnable(GL_BLEND) # mistura de cores
    glBlendFunc(GL_SRC_ALPHA, GL_ONE_MINUS_SRC_ALPHA) # mistura de cores
    glHint(GL_POINT_SMOOTH_HINT, GL_NICEST) # melhor qualidade de Anti-aliasing para pontos
    glHint(GL_LINE_SMOOTH_HINT, GL_NICEST) # melhor qualidade de Anti-aliasing para linhas
    glMatrixMode(GL_PROJECTION) # matriz de projeção
    glLoadIdentity() # carrega a matriz de identidade
    gluOrtho2D(0, LARGURA, 0, ALTURA) # matriz de projeção
    glMatrixMode(GL_MODELVIEW) # matriz de visualização
    glLoadIdentity() # carrega a matriz de identidade


def desenhar_estrela(x, y, tamanho, brilho=1.0):
    glColor3f(1.0, 1.0, 1.0)  # Branco (RGB)
    glPointSize(5)            # Tamanho 5 pixels
    glBegin(GL_POINTS)        # Começa a desenhar pontos
    glVertex2f(x, y)          # Posição do ponto
    glEnd()                   # Termina


def desenhar_linha_constelacao(x1, y1, x2, y2):
    glColor4f(0.5, 0.6, 0.9, 0.6)
    glLineWidth(1.5)
    glBegin(GL_LINES)
    glVertex2f(x1, y1)
    glVertex2f(x2, y2)
    glEnd()


def desenhar_constelacao_virgem():
    offset_x = 100
    offset_y = 280
    escala_x = 600
    escala_y = 350

    # Primeiro desenha as linhas
    for estrela1, estrela2 in CONEXOES_VIRGEM:
        x1 = offset_x + ESTRELAS_VIRGEM[estrela1][0] * escala_x
        y1 = offset_y + ESTRELAS_VIRGEM[estrela1][1] * escala_y
        x2 = offset_x + ESTRELAS_VIRGEM[estrela2][0] * escala_x
        y2 = offset_y + ESTRELAS_VIRGEM[estrela2][1] * escala_y
        desenhar_linha_constelacao(x1, y1, x2, y2)

    # Depois desenha as estrelas (por cima das linhas)
    for nome, pos in ESTRELAS_VIRGEM.items():
        x = offset_x + pos[0] * escala_x
        y = offset_y + pos[1] * escala_y
        tamanho = BRILHO_ESTRELAS.get(nome, 3.0)
        desenhar_estrela(x, y, tamanho)


def desenhar_ponto_morse(x, y, tamanho=6):
    glColor4f(0.9, 0.95, 1.0, 1.0)
    glPointSize(tamanho)
    glBegin(GL_POINTS)
    glVertex2f(x, y)
    glEnd()


def desenhar_traco_morse(x, y, comprimento=25):
    glColor4f(0.9, 0.95, 1.0, 1.0)
    glLineWidth(4.0)
    glBegin(GL_LINES)
    glVertex2f(x, y)
    glVertex2f(x + comprimento, y)
    glEnd()


def desenhar_nome_morse(nome):
    morse_texto = converter_para_morse(nome)

    x_inicio = 50
    y_linha = 180
    x = x_inicio

    espaco_simbolo = 12      # Espaço entre . e -
    espaco_letra = 35        # Espaço entre letras
    comprimento_traco = 25

    glColor4f(0.7, 0.75, 0.9, 0.8) # cor do texto

    for char, codigo in morse_texto: 
        for simbolo in codigo:
            if simbolo == '.':
                desenhar_ponto_morse(x, y_linha)
                x += espaco_simbolo
            elif simbolo == '-':
                desenhar_traco_morse(x, y_linha, comprimento_traco)
                x += comprimento_traco + espaco_simbolo

        x += espaco_letra


def desenhar_legenda_morse(nome):
    morse_texto = converter_para_morse(nome)

    x = 50
    y = 100

    for char, codigo in morse_texto:
        if char != ' ':
            # Desenha cada letra e seu código
            glColor4f(0.6, 0.65, 0.8, 0.7)

            # Pequeno indicador para cada letra
            x_temp = x
            for simbolo in codigo:
                if simbolo == '.':
                    glPointSize(4)
                    glBegin(GL_POINTS)
                    glVertex2f(x_temp, y)
                    glEnd()
                    x_temp += 8
                elif simbolo == '-':
                    glLineWidth(2.5)
                    glBegin(GL_LINES)
                    glVertex2f(x_temp, y)
                    glVertex2f(x_temp + 15, y)
                    glEnd()
                    x_temp += 20

            x += 100


def desenhar_separador():
    glColor4f(0.4, 0.45, 0.7, 0.3)
    glLineWidth(1.0)
    glBegin(GL_LINES) # começa a desenhar linhas
    glVertex2f(50, 240) # inicio
    glVertex2f(LARGURA - 50, 240) # fim
    glEnd()

    for i in range(5):
        x = 50 + i * (LARGURA - 100) / 4
        glColor4f(0.6, 0.65, 0.9, 0.6)
        glPointSize(4)
        glBegin(GL_POINTS)
        glVertex2f(x, 240)
        glEnd()



def main():
    pygame.init()

    # Configuração para macOS
    pygame.display.gl_set_attribute(pygame.GL_CONTEXT_MAJOR_VERSION, 2)
    pygame.display.gl_set_attribute(pygame.GL_CONTEXT_MINOR_VERSION, 1)


    nome = "GABRIEL"

    # tela principal
    tela = pygame.display.set_mode((LARGURA, ALTURA), DOUBLEBUF | OPENGL)
    pygame.display.set_caption("✦ Constelação de Virgo - Gabriel em Código Morse ✦")

    nome_morse = converter_para_morse(nome)
    print(nome_morse)

    inicializar_opengl()


# loop principal
    clock = pygame.time.Clock()
    rodando = True
    while rodando:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                rodando = False
            elif evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_ESCAPE:
                    rodando = False
        # Limpa a tela
        glClear(GL_COLOR_BUFFER_BIT)
        desenhar_constelacao_virgem()
        desenhar_separador()
        desenhar_nome_morse(nome)
        pygame.display.flip()
        clock.tick(60)
    pygame.quit()

if __name__ == "__main__":
    main()