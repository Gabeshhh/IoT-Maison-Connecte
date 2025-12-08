from machine import Pin
import time

class SteamSensor:
    def __init__(self, pin):
        self.capteur = Pin(pin, Pin.IN)
        self.etat_precedent = None

    def check(self, led):
        etat = self.capteur.value()

        if etat != self.etat_precedent:
            self.etat_precedent = etat

            t = time.localtime()
            h, m, s = t[3], t[4], t[5]

            if etat == 1:
                print(f"Vapeur détectée à : {h:02d}h{m:02d}m{s:02d}s! Changement d'état.")
                led.on()
            else:
                print(f"Aucune vapeur à : {h:02d}h{m:02d}m{s:02d}s!")
                led.off()

        time.sleep(0.1)
