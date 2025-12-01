from machine import Pin
import time


class SteamSensor:
    def __init__(self, pin):
        self.capteur = Pin(pin, Pin.IN)
        self.etatprec = None

    def check(self, led):
        etat = self.capteur.value()  # 0 ou 1

        if etat != self.etatprec:
            self.etatprece = etat

            # Récupération de l'heure formatée
            t = time.localtime()
            heures = t[3]
            minutes = t[4]
            secondes = t[5]

            if etat == 1:
                print(f"Mouvement détecté à : {heures:02d}h{minutes:02d}s{secondes:02d} ! Changement d'état.")
                led.off()

            elif etat == 0:
                print(f"Aucun mouvement détecté à : {heures:02d}h{minutes:02d}s{secondes:02d}.")
                led.on()

        # On limite la boucle interne
        time.sleep(0.1)
