from machine import Pin, PWM, I2C
from time import sleep_ms
import neopixel
import ssd1306

# OLED SSD1306 128x64 · SDA = GP2, SCL = GP3, I2C1
i2c = I2C(1, scl=Pin(3), sda=Pin(2), freq=400000)
oled = ssd1306.SSD1306_I2C(128, 64, i2c, addr=0x3C)


def mostrar_oled(textos):
    oled.fill(0)
    y = 0
    for texto in textos:
        oled.text(texto, 5, y)
        y += 10
    oled.show()


# LED RGB
led_r = PWM(Pin(13))
led_g = PWM(Pin(11))
led_b = PWM(Pin(12))
for led in (led_r, led_g, led_b):
    led.freq(1000)

# Matriz WS2812 e buzzer
matriz = neopixel.NeoPixel(Pin(7), 25)
buzzer = PWM(Pin(21))


def som_bem_vindo():
    notas = [(523, 150), (659, 150), (784, 250)]
    for freq, tempo in notas:
        buzzer.freq(freq)
        buzzer.duty_u16(20000)
        sleep_ms(tempo)
        buzzer.duty_u16(0)
        sleep_ms(50)


def animacao_inicio():
    for i in range(25):
        matriz[i] = (0, 0, 0)
    matriz.write()

    # Centro da matriz
    matriz[11] = (80, 0, 0)
    matriz[12] = (0, 80, 0)
    matriz[13] = (0, 0, 80)
    matriz.write()
    som_bem_vindo()
    sleep_ms(1500)

    for i in range(25):
        matriz[i] = (0, 0, 0)
    matriz.write()


# Botões
botao_verde = Pin(10, Pin.IN, Pin.PULL_UP)
botao_azul = Pin(6, Pin.IN, Pin.PULL_UP)
botao_vermelho = Pin(5, Pin.IN, Pin.PULL_UP)
botao_apagar = Pin(22, Pin.IN, Pin.PULL_UP)

vermelho = False
verde = False
azul = False


def atualizar_oled():
    if vermelho and verde and azul:
        mostrar_oled(["COLOR LAB","","R+G+B","","BRANCO"])
    elif vermelho and verde:
        mostrar_oled(["COLOR LAB","","R + G","","AMARELO"])
    elif vermelho and azul:
        mostrar_oled(["COLOR LAB","","R + B","","MAGENTA"])
    elif verde and azul:
        mostrar_oled(["COLOR LAB","","G + B","","CIANO"])
    elif vermelho:
        mostrar_oled(["COLOR LAB","","VERMELHO"])
    elif verde:
        mostrar_oled(["COLOR LAB","","VERDE"])
    elif azul:
        mostrar_oled(["COLOR LAB","","AZUL"])
    else:
        mostrar_oled(["COLOR LAB", "", "Nenhuma", "cor ligada"])


def atualizar():
    r = 255 if vermelho else 0
    g = 255 if verde else 0
    b = 255 if azul else 0

    # LED RGB em brilho máximo e matriz a 15%
    led_r.duty_u16(r * 257)
    led_g.duty_u16(g * 257)
    led_b.duty_u16(b * 257)
    cor = (int(r * 0.15), int(g * 0.15), int(b * 0.15))
    for i in range(25):
        matriz[i] = cor
    matriz.write()
    atualizar_oled()


def esperar_soltar(botao):
    while botao.value() == 0:
        sleep_ms(10)
    sleep_ms(50)


mostrar_oled(["COLOR LAB", "", "Bem vindo!", "Misture luz", "e descubra"])
sleep_ms(2000)
animacao_inicio()
atualizar()

while True:
    # A = verde
    if botao_verde.value() == 0:
        verde = not verde
        atualizar()
        esperar_soltar(botao_verde)

    # B = azul
    if botao_azul.value() == 0:
        azul = not azul
        atualizar()
        esperar_soltar(botao_azul)

    # C = vermelho
    if botao_vermelho.value() == 0:
        vermelho = not vermelho
        atualizar()
        esperar_soltar(botao_vermelho)

    if botao_apagar.value() == 0:
        vermelho = False
        verde = False
        azul = False
        atualizar()
        esperar_soltar(botao_apagar)

    sleep_ms(10)
