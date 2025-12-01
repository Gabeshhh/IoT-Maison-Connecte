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

            temps = time.localtime()
            heures = temps[3]
            minutes = temps[4]
            secondes = temps[5]

            if etat == 1:
                print(f"Mouvement détecté à : {heures:02d}h{minutes:02d}s{secondes:02d} ! Changement d'état.")
                led.off()
            else:
                print(f"Aucun mouvement détecté à : {heures:02d}h{minutes:02d}s{secondes:02d}.")
                led.on()

        time.sleep(0.1)
