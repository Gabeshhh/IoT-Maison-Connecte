from machine import I2C, Pin
import time
from lcd_api import LcdApi        # bibliothèque de base pour LCD
from i2c_lcd import I2cLcd        # adaptation I2C

class LCDScreen:
    def __init__(self, i2c_scl, i2c_sda, i2c_addr=0x27, rows=2, cols=16):
        i2c = I2C(0, scl=Pin(i2c_scl), sda=Pin(i2c_sda), freq=400000)
        self.lcd = I2cLcd(i2c, i2c_addr, rows, cols)
        self.lcd.clear()

    def write(self, line, text):
        """Écrit du texte sur une ligne (0 ou 1 pour 16x2)"""
        if line >= self.lcd.num_lines:
            print("Erreur : ligne LCD invalide")
            return
        self.lcd.move_to(0, line)
        self.lcd.putstr(text.ljust(self.lcd.num_columns))  # complète la ligne

    def clear(self):
        """Efface l'écran"""
        self.lcd.clear()

    def scroll_text(self, line, text, delay=0.3):
        """Fait défiler un texte trop long pour la ligne"""
        max_len = self.lcd.num_columns
        if len(text) <= max_len:
            self.write(line, text)
            return
        for i in range(len(text) - max_len + 1):
            self.write(line, text[i:i+max_len])
            time.sleep(delay)
