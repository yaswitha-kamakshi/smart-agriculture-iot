import json, random, time
import paho.mqtt.client as mqtt

soil, pump = 40.0, False

def on_message(c, u, msg):
    global pump
    pump = msg.payload.decode() == "ON"

c = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
c.on_message = on_message
c.connect("localhost", 1883)
c.subscribe("farm/node1/pump/set")
c.loop_start()

while True:
    temp = 28 + 5 * random.uniform(-1, 1)
    hum = 60 + 10 * random.uniform(-1, 1)
    light = max(0, int(700 + 300 * random.uniform(-1, 1)))
    soil += 3.0 if pump else -0.6 - 0.02 * (temp - 28)
    soil = max(0, min(100, soil))
    data = dict(temp=round(temp, 1), hum=round(hum, 1),
                soil=round(soil, 1), light=light, pump=pump)
    c.publish("farm/node1/data", json.dumps(data))
    print(data)
    time.sleep(2)