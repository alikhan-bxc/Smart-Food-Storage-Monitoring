# System Architecture

## 1. Project Overview

The Smart Food Storage and Spoilage Risk Monitoring System monitors temperature and humidity conditions in food storage environments. It processes sensor or simulated readings and displays the results through a web dashboard.

The system identifies potential storage-condition risks using configurable temperature thresholds. It does not directly detect bacteria or confirm food spoilage.

## 2. System Components

- **ESP32:** Microcontroller used to collect sensor readings.
- **DHT11:** Measures temperature and relative humidity.
- **MQTT:** Communication protocol used to transmit readings.
- **FastAPI:** Backend responsible for receiving, processing, and providing data.
- **SQLite:** Stores sensor readings, alerts, and system settings.
- **Web Dashboard:** Displays measurements, charts, alerts, and configuration controls.
- **Simulator:** Generates sample readings for software demonstrations.

## 3. Data Flow

1. The DHT11 measures temperature and humidity.
2. The ESP32 reads the sensor values.
3. The ESP32 sends readings through MQTT.
4. The backend receives and validates incoming messages.
5. Valid readings are stored in the SQLite database.
6. The alert system evaluates temperature against configured thresholds.
7. The dashboard retrieves data from the backend API.
8. Users can modify warning and critical temperature thresholds through the dashboard.

## 4. Communication

- ESP32 to backend: MQTT
- Simulator to backend: MQTT
- Dashboard to backend: HTTP REST API
- Backend to database: SQLite

## 5. Demonstration Mode

When physical hardware is unavailable, the simulator generates sample temperature and humidity readings and publishes them through MQTT.

Simulated readings are identified separately from physical sensor readings.

## 6. Limitations

- DHT11 provides basic environmental measurements and is not a calibrated food-safety instrument.
- Temperature thresholds are configurable demonstration values, not universal food-safety standards.
- The system estimates environmental risk; it does not directly detect food spoilage.
- The public MQTT broker is intended for educational demonstration, not production use.
