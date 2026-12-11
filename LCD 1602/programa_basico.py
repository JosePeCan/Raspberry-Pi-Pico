from machine import I2C, Pin
from lcd import LCD
from time import sleep

i2c = I2C(0, sda=Pin(0), scl=Pin(1), freq=400000)
lcd = LCD(i2c, addr=0x27, cols=16, rows=2)

lcd.putstr("Hola Pico!")
lcd.move_to(0, 1)
lcd.putstr("MicroPython")

n = 0
while True:
    lcd.move_to(12, 1)
    lcd.putstr("{:4d}".format(n))
    n += 1
    sleep(1)
