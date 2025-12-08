from machine import Pin

class Buttons:
    def __init__(self, pin1, pin2):
        self.button1 = Pin(pin1, Pin.IN, Pin.PULL_UP)
        self.button2 = Pin(pin2, Pin.IN, Pin.PULL_UP)
        self.etat_prec1 = 1  # pull-up = état haut par défaut
        self.etat_prec2 = 1

    def check(self):
        etat1 = self.button1.value()
        etat2 = self.button2.value()

        if etat1 != self.etat_prec1:
            self.etat_prec1 = etat1
            if etat1 == 0:
                print("Bouton 1 pressé !")
            else:
                print("Bouton 1 relâché !")

        if etat2 != self.etat_prec2:
            self.etat_prec2 = etat2
            if etat2 == 0:
                print("Bouton 2 pressé !")
            else:
                print("Bouton 2 relâché !")
