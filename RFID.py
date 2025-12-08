from mfrc522 import MFRC522
from machine import Pin, SPI

class RFIDReader:
    def __init__(self, sck, mosi, miso, rst, cs):
        spi = SPI(1, baudrate=1000000, sck=Pin(sck), mosi=Pin(mosi), miso=Pin(miso))
        self.rdr = MFRC522(spi, Pin(cs), Pin(rst))

    def check(self):
        (stat, tag_type) = self.rdr.request(self.rdr.REQIDL)
        if stat == self.rdr.OK:
            (stat, uid) = self.rdr.anticoll()
            if stat == self.rdr.OK:
                uid_str = "".join("{:02X}".format(x) for x in uid)
                print(f"Carte détectée : {uid_str}")
                return uid_str
        return None
