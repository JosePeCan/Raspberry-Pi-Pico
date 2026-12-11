from time import sleep_ms, sleep_us

class LCD:
    def __init__(self, i2c, addr=0x27, cols=16, rows=2):
        self.i2c, self.addr, self.cols, self.rows = i2c, addr, cols, rows
        self.bl = 0x08  # retroiluminación
        sleep_ms(50)
        for _ in range(3):
            self._write4(0x30)
            sleep_ms(5)
        self._write4(0x20)      # modo 4 bits
        self.cmd(0x28)          # 2 líneas, 5x8
        self.cmd(0x0C)          # display on, sin cursor
        self.cmd(0x06)          # cursor avanza a la derecha
        self.clear()

    def _write4(self, data):
        self.i2c.writeto(self.addr, bytes([data | self.bl | 0x04]))   # E = 1
        sleep_us(1)
        self.i2c.writeto(self.addr, bytes([(data | self.bl) & ~0x04])) # E = 0
        sleep_us(50)

    def _send(self, val, rs):
        self._write4((val & 0xF0) | rs)
        self._write4(((val << 4) & 0xF0) | rs)

    def cmd(self, c):
        self._send(c, 0)

    def clear(self):
        self.cmd(0x01)
        sleep_ms(2)

    def move_to(self, col, row):
        offsets = (0x00, 0x40, 0x14, 0x54)
        self.cmd(0x80 | (col + offsets[row]))

    def putstr(self, s):
        for ch in s:
            self._send(ord(ch), 1)
            
    def custom_char(self, loc, data):
        self.cmd(0x40 | ((loc & 7) << 3))
        for fila in data:
            self._send(fila, 1)
        self.cmd(0x80)

    def backlight(self, on=True):
        self.bl = 0x08 if on else 0x00
        self.i2c.writeto(self.addr, bytes([self.bl]))
