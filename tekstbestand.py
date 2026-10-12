from gpiozero import MCP3008
from time import sleep
import time
tmp=MCP3008(0)
import board
import adafruit_dht
dhtDevice= adafruit_dht.DHT22(board.D18)
import csv
while True:
    spanning= (tmp.value/1)*5
    temp=(spanning-0.5)/0.01
    sleep(1)
    print(temp)
    try:
        temperature_c = dhtDevice.temperature
        temperature_f = temperature_c*(9/5)+32
        humidity= dhtDevice.humidity
        print(f"temp:{temperature_f:.1f}")

    except RuntimeError as error:
        print(error.args[0])
        time.sleep(2.0)
        continue
    except Exception as error:
        dhtDevice.exit()
        raise error