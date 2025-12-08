import PinsConfig
import Boutons
import Buzzer
import GasSensor
import HTempSensor
import LCDScreen
import Moteur
import PIR
import RFID
import Servomoteurs
import SteamSensor
import YLed

btn = Boutons.Boutons(PinsConfig.Boutons)
bzz = Buzzer.Buzzer(PinsConfig.Buzzer)
gss = GasSensor.GasSensor(PinsConfig.GasSensor)
htss = HTempSensor.HTempSensor(PinsConfig.HTempSensor)
lcd = LCDScreen.LCDScreen(PinsConfig.LCDScreen)
mtr = Moteur.Moteur(PinsConfig.Moteur)
pir = PIR.PIR(PinsConfig.PIR)
rfid = RFID.RFID(PinsConfig.RFID)
srvm = Servomoteurs.Servomoteurs(PinsConfig.Servomoteurs)
stss = SteamSensor.SteamSensor(PinsConfig.SteamSensor)
led = YLed.Led(PinsConfig.YLed)




while True:
    pir.check(led)