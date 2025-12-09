from machine import Pin, ADC

class GasSensor:
    def __init__(self, pin):
        self.capteur = ADC(Pin(pin))
        self.capteur.atten(ADC.ATTN_11DB)

    def check(self):
        valeur = self.capteur.read()
        print(f"Niveau de gaz : {valeur}")
        return valeur

    def detect(self, seuil=2000):
        return self.capteur.read() > seuil
