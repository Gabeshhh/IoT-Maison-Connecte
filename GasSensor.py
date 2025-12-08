from machine import Pin, ADC

class GasSensor:
    def __init__(self, pin):
        self.capteur = ADC(Pin(pin))
        self.capteur.atten(ADC.ATTN_11DB)  # lecture 0-3.3V

    def check(self):
        valeur = self.capteur.read()  # 0 à 4095
        print(f"Niveau de gaz : {valeur}")
        return valeur
