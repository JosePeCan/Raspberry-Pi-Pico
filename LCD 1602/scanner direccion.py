from machine import I2C, Pin
i2c = I2C(0, sda=Pin(0), scl=Pin(1), freq=400000)
print([hex(d) for d in i2c.scan()])   # normalmente ['0x27'] o ['0x3f']
