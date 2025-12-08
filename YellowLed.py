from machine import Pin
#LED éteinte par défaut ?
class YellowLed:
    def __init__(self, pin):
        self.led = Pin(pin, Pin.OUT)

    def on(self):
        self.led.value(1)

    def off(self):
        self.led.value(0)
