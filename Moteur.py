from machine import Pin

class Motor:
    def __init__(self, pin):
        self.motor = Pin(pin, Pin.OUT)
        self.off()

    def on(self):
        self.motor.value(1)

    def off(self):
        self.motor.value(0)
