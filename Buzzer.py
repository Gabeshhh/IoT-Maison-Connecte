from machine import Pin
import time

class Buzzer:
    def __init__(self, pin):
        self.buzzer = Pin(pin, Pin.OUT)
        self.off()

    def on(self):
        self.buzzer.value(1)

    def off(self):
        self.buzzer.value(0)

    def beep(self, duree=0.2):
        self.on()
        time.sleep(duree)
        self.off()
