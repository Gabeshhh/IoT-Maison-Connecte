from machine import Pin, PWM

class RGBLed:
    def __init__(self, pin_r, pin_g, pin_b):
        self.red = PWM(Pin(pin_r), freq=1000)
        self.green = PWM(Pin(pin_g), freq=1000)
        self.blue = PWM(Pin(pin_b), freq=1000)
        self.off()

    def set_color(self, r, g, b):
        """Valeurs de 0 à 1023 (0 = éteint, 1023 = maximum)."""
        self.red.duty(r)
        self.green.duty(g)
        self.blue.duty(b)

    def off(self):
        self.set_color(0, 0, 0)

    def red_color(self):
        self.set_color(1023, 0, 0)

    def green_color(self):
        self.set_color(0, 1023, 0)

    def blue_color(self):
        self.set_color(0, 0, 1023)

    def yellow_color(self):
        self.set_color(1023, 1023, 0)

    def cyan_color(self):
        self.set_color(0, 1023, 1023)

    def magenta_color(self):
        self.set_color(1023, 0, 1023)

    def white_color(self):
        self.set_color(1023, 1023, 1023)
