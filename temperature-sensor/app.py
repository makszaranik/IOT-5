from counterfit_connection import CounterFitConnection
CounterFitConnection.init('127.0.0.1', 5001)
import time
from counterfit_shims_seeed_python_dht import DHT
import paho.mqtt.client as mqtt
import json

sensor = DHT("11", 65)

id = '55f87538-1ef0-4378-863d-72ffa5155e8f'
client_name =  id + 'temperature_sensor_client'
client_telemetry_topic = id + '/telemetry'

mqtt_client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2, client_name)
mqtt_client.connect('test.mosquitto.org')
mqtt_client.loop_start()
print("MQTT connected!")


while True:
    _, temp = sensor.read()
    telemetry = json.dumps({'temperature': temp})
    mqtt_client.publish(client_telemetry_topic, telemetry)
    print("Sending telemetry:", telemetry)
    time.sleep(10 * 60)
