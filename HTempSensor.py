import dht
from machine import Pin

class TempHumidity:
    def __init__(self, pin):
        self.capteur = dht.DHT11(Pin(pin))  # ou DHT22 selon ton capteur

    def check(self):
        self.capteur.measure()
        t = self.capteur.temperature()
        h = self.capteur.humidity()
        print(f"Température: {t}°C, Humidité: {h}%")
        return t, h
