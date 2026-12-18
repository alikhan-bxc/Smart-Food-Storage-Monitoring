
import json
import time
import random
import paho.mqtt.client as mqtt

BROKER = "broker.hivemq.com"
PORT = 1883

TOPIC = "food_storage/fridge_001/telemetry"

DEVICE_ID = "FRIDGE_001"

temperature = 4.0
humidity = 50.0

scenarios = [
    "NORMAL",
    "TEMPERATURE_RISE",
    "CRITICAL",
    "RECOVERY"
]

scenario_index = 0
reading_count = 0

def generate_reading(scenario):
    global temperature, humidity

    if scenario == "NORMAL":
        temperature = random.uniform(3.0, 4.5)

    elif scenario == "TEMPERATURE_RISE":
        temperature += random.uniform(0.3, 0.8)

    elif scenario == "CRITICAL":
        temperature = random.uniform(8.0, 10.0)

    elif scenario == "RECOVERY":
        temperature = random.uniform(3.0, 4.0)

    humidity = random.uniform(45.0, 65.0)

    return {
        "device_id": DEVICE_ID,
        "temperature_c": round(temperature, 2),
        "humidity_pct": round(humidity, 2),
        "source": "simulated"
    }


def main():
    global scenario_index, reading_count

    client = mqtt.Client(
        callback_api_version=mqtt.CallbackAPIVersion.VERSION2
    )

    client.connect(BROKER, PORT, 60)
    client.loop_start()

    print("Virtual IoT Device Started")

    try:
        while True:

            scenario = scenarios[scenario_index]

            data = generate_reading(scenario)

            client.publish(
                TOPIC,
                json.dumps(data),
                qos=1
            )

            print("Scenario:", scenario)
            print("Published:", data)
            print("-----------------------")

            reading_count += 1

            # Change scenario every 10 readings
            if reading_count % 10 == 0:
                scenario_index = (
                    scenario_index + 1
                ) % len(scenarios)

            time.sleep(3)

    except KeyboardInterrupt:
        print("Simulator stopped.")

    finally:
        client.loop_stop()
        client.disconnect()


if __name__ == "__main__":
    main()
