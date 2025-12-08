from machine import Pin, PWM

class Servos:
    def __init__(self, pin1, pin2):
        self.servo1 = PWM(Pin(pin1), freq=50)
        self.servo2 = PWM(Pin(pin2), freq=50)
        self.angle1 = 0
        self.angle2 = 0
    
    def set_angle1(self, angle):
        self.angle1 = max(0, min(180, angle))
        duty = int(40 + (self.angle1 / 180) * 115)  # correspond à 1ms-2ms
        self.servo1.duty(duty)
        print(f"Servo 1 à {self.angle1}°")

    def set_angle2(self, angle):
        self.angle2 = max(0, min(180, angle))
        duty = int(40 + (self.angle2 / 180) * 115)
        self.servo2.duty(duty)
        print(f"Servo 2 à {self.angle2}°")
