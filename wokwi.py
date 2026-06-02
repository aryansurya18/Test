from machine import Pin
import time

green = Pin(4, Pin.OUT)
yellow = Pin(5, Pin.OUT)
red = Pin(2, Pin.OUT)

button = Pin(15, Pin.IN, Pin.PULL_UP)

cycle_count = 0

def all_off():
    green.off()
    yellow.off()
    red.off()

all_off()

while True:

    if button.value() == 0:
        print("EMERGENCY")
        all_off()

        green.on()
        time.sleep(5)
        green.off()

    print("GREEN")
    green.on()
    time.sleep(5)
    green.off()

    print("YELLOW")
    yellow.on()
    time.sleep(2)
    yellow.off()

    print("RED")
    red.on()
    time.sleep(5)
    red.off()

    cycle_count += 1
    print("Cycles:", cycle_count)