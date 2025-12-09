from GasSensor import GasSensor
from Motor import Motor
from Servomotors import DoorServo, WindowServo
from RFID import RFID
from SteamSensor import SteamSensor
from HTempSensor import HTempSensor
from LCDScreen import LCDScreen
from YellowLed import YellowLed
from PIR import PIR
from Buttons import Buttons
from Buzzer import Buzzer

import time


gas = GasSensor()
motor = Motor()
door_servo = DoorServo()
window_servo = WindowServo()

rfid = RFID()

steam = SteamSensor()
htemp = HTempSensor()

lcd = LCDScreen()
yellow_led = YellowLed()

pir = PIR()
buttons = Buttons()
buzzer = Buzzer()

# fonctions de scénarios
def scenario_gaz():
    if gas.detect():
        print("Gaz détecté")

        motor.on()
        door_servo.open()

        # attendre la fin de la détection du gaz
        while gas.detect():
            time.sleep(0.5)

        motor.off()
        door_servo.close()


def scenario_rfid():
    if rfid.card_detected():
        print("Carte RFID détectée")

        door_servo.open()
        time.sleep(10)
        door_servo.close()


def scenario_vapeur_humidite_temperature():

    if steam.detect():
        print("Vapeur détectée")

        h, t = htemp.read_values()
        lcd.display(f"H: {h}%  T: {t}C")

        # 1er seuil
        if h > 60 or t > 30:
            yellow_led.on()

        # 2e seuil
        if h > 80 or t > 40:
            motor.on()
            window_servo.open()

            # attendre une redescente des valeurs
            while True:
                h, t = htemp.read_values()
                if h <= 60 and t <= 30:
                    break
                time.sleep(0.5)

            motor.off()
            window_servo.close()


def scenario_pir_boutons_buzzer():

    if pir.motion_detected():
        print("Mouvement détecté")

        buttons.enable()

        if buttons.two_pressed():
            buzzer.on()
            time.sleep(3)
            buzzer.off()

        else:
            buttons.disable()


print("Système démarré.")

while True:

    scenario_gaz()
    scenario_rfid()
    scenario_vapeur_humidite_temperature()
    scenario_pir_boutons()

    time.sleep(0.05)

"""
exemple d'utilisation RGB LED
from RGBLed import RGBLed

rgb = RGBLed(pin_r=21, pin_g=22, pin_b=23)

rgb.red_color()
sleep(1)
rgb.green_color()
sleep(1)
rgb.blue_color()
sleep(1)
rgb.white_color()
"""