from gpiozero import MCP3008
from time import sleep
from gpiozero import LED
led=LED(3)
while True:
    potmeter = MCP3008(0)
    led.on()
    sleep(potmeter.value)
    led.off()
