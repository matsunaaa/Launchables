from gpiozero import Servo
from time import sleep

servo = Servo(18, min_pulse_width=0.001, max_pulse_width=0.002)

while True:
    servo.min()
    sleep(1)
    servo.mid()
    sleep(1)
    servo.max()
    sleep(1)