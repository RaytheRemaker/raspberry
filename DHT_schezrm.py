
from lcd_api import LcdApi
from i2c_lcd import I2cLcd
from time import sleep
from gpiozero import Button
import time
import board
import adafruit_dht

I2C_ADDR = 0x27
I2C_NUM_ROWS = 2
I2C_NUM_COLS = 16

lcd = I2cLcd(1, I2C_ADDR, I2C_NUM_ROWS, I2C_NUM_COLS)

knop = Button(17)

temperatuur = 0
luchtvochtigheid = 0

teller = 0

sleep(5)

dhtDevice = adafruit_dht.DHT11(board.D13)

while True:

    
    if knop.is_pressed:
        teller += 1

        if teller == 3:
            teller = 0

        

    try:
        
        temperature_c = dhtDevice.temperature
        temperature_f = temperature_c * (9 / 5) + 32
        humidity = dhtDevice.humidity

    except RuntimeError as error:
        print(error.args[0])
        sleep(2.0)
        continue

    except Exception as error:
        dhtDevice.exit()
        raise error

    
    huidige_tijd = time.ctime()
    tijd_in_seconden = time.time()
    tijdzone = time.tzname

    lcd.clear()

   
    if teller == 0:
        lcd.move_to(0, 0)
        lcd.putstr(time.strftime("%d/%m %H:%M"))

        lcd.move_to(0, 1)
        lcd.putstr(f"Temp: {temperature_c:.1f} C")

    
    elif teller == 1:
        lcd.move_to(0, 0)
        lcd.putstr(time.strftime("%d/%m %H:%M"))

        lcd.move_to(0, 1)
        lcd.putstr(f"Lucht: {humidity}%")

    elif teller == 2:
        lcd.move_to(0, 0)
        lcd.putstr(f"Temp: {temperature_c:.1f} C")

        lcd.move_to(0, 1)
        lcd.putstr(f"Lucht: {humidity}%")

    sleep(1)
