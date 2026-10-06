from gpiozero import LED,MCP3008
from time import sleep
led1=LED(2)
led2=LED(3)
led3=LED(4)
led4=LED(17)
led5=LED(27)
led6=LED(21)
tmp=MCP3008(0)
while True:
    spanning= (tmp.value/1)*5
    temp=(spanning-0.5)/0.01
    sleep(1)
    print(temp)

    if temp>0:
        led1.on
    else:
        led1.off
    if temp>5:
        led2.on
    else:
        led2.off
    if temp>10:
        led3.on
    else:
        led3.off
    if temp>15:
        led4.on
    else:
        led4.off
    if temp>20:
        led5.on
    else:
        led5.off
    if temp>25:
        led6.on
    else:
        led6.off
    
  