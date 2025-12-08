from PinsConfig import PinsConfig
import Buttons
import Buzzer
import GasSensor
import HTempSensor
import LCDScreen
import Motor
import PIR
import RFID
import Servomotors
import SteamSensor
import YellowLed
import RGBLed

# composants mono-pin
buzzer = Buzzer.Buzzer(PinsConfig.Buzzer)
gas_sensor = GasSensor.GasSensor(PinsConfig.GasSensor)
temp_humi_sensor = HTempSensor.HTempSensor(PinsConfig.HTempSensor)
pir_sensor = PIR.PIR(PinsConfig.PIR)
steam_sensor = SteamSensor.SteamSensor(PinsConfig.steam_sensor)
yellow_led = YellowLed.YellowLed(PinsConfig.yellow_led)
rgb_led = RGBLed.RGBLed(PinsConfig.rgb_led)

# composants multi-pins
buttons = Buttons.Buttons(*PinsConfig.Buttons)
lcd_screen = LCDScreen.LCDScreen(*PinsConfig.LCDScreen)
motor = Motor.Motor(*PinsConfig.Motor)
rfid_reader = RFID.RFID(*PinsConfig.RFID)
servos = Servomotors.Servomotors(*PinsConfig.Servomotors)

while True:
    pir.check(led)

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