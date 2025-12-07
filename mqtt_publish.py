import time
import json
import paho.mqtt.client as mqtt

# REQUIRED FIELDS
student_name = "Tharun"
unique_id = "42111355"
topic = "home/tharun-2025/sensor"

broker = "localhost"
port = 1883

client = mqtt.Client()
client.connect(broker, port, 60)

print("Publishing sensor data to MQTT...")
print(f"Student: {student_name}")
print(f"Register Number: {unique_id}")
print(f"Topic: {topic}")
print("--------------------------------")

while True:
    data = {
        "temperature": 25,
        "humidity": 60,
        "vibration": 5   # extra sensor
    }

    client.publish(topic, json.dumps(data))
    print("Published:", data)

    time.sleep(3)
