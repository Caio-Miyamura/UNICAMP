from machine import Pin, PWM, I2C
from time import sleep_ms
import neopixel
import ssd1306

# OLED SSD1306 128x64 · SDA = GP2, SCL = GP3, I2C1
i2c = I2C(1, scl=Pin(3), sda=Pin(2), freq=400000)
oled = ssd1306.SSD1306_I2C(128, 64, i2c, addr=0x3C)


def show_oled(lines):
    oled.fill(0)
    y = 0
    for line in lines:
        oled.text(line, 5, y)
        y += 10
    oled.show()


# RGB LED
led_r = PWM(Pin(13))
led_g = PWM(Pin(11))
led_b = PWM(Pin(12))
for led in (led_r, led_g, led_b):
    led.freq(1000)

# WS2812 matrix and buzzer
matrix = neopixel.NeoPixel(Pin(7), 25)
buzzer = PWM(Pin(21))


def play_welcome_sound():
    notes = [(523, 150), (659, 150), (784, 250)]
    for freq, duration in notes:
        buzzer.freq(freq)
        buzzer.duty_u16(20000)
        sleep_ms(duration)
        buzzer.duty_u16(0)
        sleep_ms(50)


def startup_animation():
    for i in range(25):
        matrix[i] = (0, 0, 0)
    matrix.write()

    # Center of the matrix
    matrix[11] = (80, 0, 0)
    matrix[12] = (0, 80, 0)
    matrix[13] = (0, 0, 80)
    matrix.write()
    play_welcome_sound()
    sleep_ms(1500)

    for i in range(25):
        matrix[i] = (0, 0, 0)
    matrix.write()


# Buttons
green_button = Pin(10, Pin.IN, Pin.PULL_UP)
blue_button = Pin(6, Pin.IN, Pin.PULL_UP)
red_button = Pin(5, Pin.IN, Pin.PULL_UP)
clear_button = Pin(22, Pin.IN, Pin.PULL_UP)

red = False
green = False
blue = False


def update_oled():
    if red and green and blue:
        show_oled(["COLOR LAB","","R+G+B","","WHITE"])
    elif red and green:
        show_oled(["COLOR LAB","","R + G","","YELLOW"])
    elif red and blue:
        show_oled(["COLOR LAB","","R + B","","MAGENTA"])
    elif green and blue:
        show_oled(["COLOR LAB","","G + B","","CYAN"])
    elif red:
        show_oled(["COLOR LAB","","RED"])
    elif green:
        show_oled(["COLOR LAB","","GREEN"])
    elif blue:
        show_oled(["COLOR LAB","","BLUE"])
    else:
        show_oled(["COLOR LAB", "", "No colors", "turned on"])


def update():
    r = 255 if red else 0
    g = 255 if green else 0
    b = 255 if blue else 0

    # RGB LED at full brightness and matrix at 15%
    led_r.duty_u16(r * 257)
    led_g.duty_u16(g * 257)
    led_b.duty_u16(b * 257)
    color = (int(r * 0.15), int(g * 0.15), int(b * 0.15))
    for i in range(25):
        matrix[i] = color
    matrix.write()
    update_oled()


def wait_for_release(button):
    while button.value() == 0:
        sleep_ms(10)
    sleep_ms(50)


show_oled(["COLOR LAB", "", "Welcome!", "Mix light", "and discover"])
sleep_ms(2000)
startup_animation()
update()

while True:
    # A = green
    if green_button.value() == 0:
        green = not green
        update()
        wait_for_release(green_button)

    # B = blue
    if blue_button.value() == 0:
        blue = not blue
        update()
        wait_for_release(blue_button)

    # C = red
    if red_button.value() == 0:
        red = not red
        update()
        wait_for_release(red_button)

    if clear_button.value() == 0:
        red = False
        green = False
        blue = False
        update()
        wait_for_release(clear_button)

    sleep_ms(10)
