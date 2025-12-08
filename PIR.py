from machine import Pin
import time

class PIR:
    def __init__(self, pin):
        self.capteur = Pin(pin, Pin.IN)
        self.etatprec = None

    def check(self, led):
        etat = self.capteur.value()  # 0 ou 1

        if etat != self.etatprec:
            self.etatprec = etat

            # Récupération de l'heure formatée
            t = time.localtime()
            h, m, s = t[3], t[4], t[5]

            if etat == 1:
                print(f"Mouvement détecté à : {h:02d}h{m:02d}m{s:02d}s! Changement d'état.")
                led.off()
            else:
                print(f"Aucun mouvement détecté à : {h:02d}h{m:02d}m{s:02d}s!")
                led.on()

        # On limite la boucle interne
        time.sleep(0.1)
