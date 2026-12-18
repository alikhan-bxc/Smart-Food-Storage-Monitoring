
import json
import paho.mqtt.client as mqtt

from backend.database import save_reading
from backend.alert_system import check_temperature

BROKER = "broker.hivemq.com"
PORT = 1883

TOPIC = "food_storage/fridge_001/telemetry"


def on_connect(client, userdata, flags, reason_code, properties=None):
    if reason_code == 0:
        print("Connected to MQTT broker")
        client.subscribe(TOPIC)
        print(f"Subscribed to: {TOPIC}")
    else:
        print("MQTT connection failed:", reason_code)


def on_message(client, userdata, message):
    try:
        data = json.loads(message.payload.decode("utf-8"))

        device_id = data["device_id"]
        temperature = float(data["temperature_c"])
        humidity = float(data["humidity_pct"])
        source = data.get("source", "simulated")

        if not (-40 <= temperature <= 80):
            raise ValueError("Invalid temperature")

        if not (0 <= humidity <= 100):
            raise ValueError("Invalid humidity")

        save_reading(
            device_id,
            temperature,
            humidity,
            source
        )

        result = check_temperature(
            device_id,
            temperature
        )

        print("New reading:", data)
        print("Temperature status:", result["level"])

    except (ValueError, KeyError, TypeError, json.JSONDecodeError) as error:
        print("Invalid MQTT message:", error)


def start_mqtt():
    client = mqtt.Client(
        callback_api_version=mqtt.CallbackAPIVersion.VERSION2
    )

    client.on_connect = on_connect
    client.on_message = on_message

    client.connect(BROKER, PORT, 60)

    client.loop_start()

    return client
