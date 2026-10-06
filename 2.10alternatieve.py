from gpiozero import LEDBarGraph
from time import sleep
graph=LEDBarGraph(5,6,13,19,26,pwm=True)

graph.value=1/10
sleep(1)
graph.value=3/10
sleep(1)
graph.value=110
sleep(1)