from machine import Pin
import time

class SteamSensor:
    def __init__(self, pin):
        self.capteur = Pin(pin, Pin.IN)
        self.etat_precedent = None

    def detect(self):
        """Retourne simplement si de la vapeur est détectée."""
        return self.capteur.value() == 1

    def check(self, led=None):
        """Version avancée avec logs + option de LED."""
        etat = self.capteur.value()

        if etat != self.etat_precedent:
            self.etat_precedent = etat

            h, m, s = time.localtime()[3:6]

            if etat == 1:
                print(f"Vapeur détectée à : {h:02d}:{m:02d}:{s:02d}")
                if led: led.on()
            else:
                print(f"Aucune vapeur à : {h:02d}:{m:02d}:{s:02d}")
                if led: led.off()

        time.sleep(0.1)
