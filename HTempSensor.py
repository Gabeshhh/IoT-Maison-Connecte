import dht
from machine import Pin

class HTempSensor:
    def __init__(self, pin):
        self.capteur = dht.DHT11(Pin(pin))

    def read_values(self):
        """Récupère simplement (humidite, temperature)"""
        self.capteur.measure()
        t = self.capteur.temperature()
        h = self.capteur.humidity()
        return h, t

    def check(self):
        """Version debug : affiche en console"""
        h, t = self.read_values()
        print(f"Température: {t}°C, Humidité: {h}%")
        return h, t
