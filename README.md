# Smart Food Storage and Spoilage Risk Monitoring System

## 1. Project Overview

The Smart Food Storage and Spoilage Risk Monitoring System is an IoT-based project designed to monitor environmental conditions related to food storage and identify potential spoilage risks.

The system collects temperature and humidity data using a DHT11 sensor connected to an ESP32 microcontroller. Data is transmitted to a Python backend using the MQTT communication protocol.

The backend processes sensor readings, stores them in a database, and evaluates environmental conditions using configurable thresholds. Users can monitor the system through a web-based dashboard.

The project also includes simulated refrigerator scenarios to demonstrate different storage conditions.

## 2. Project Objectives

- Monitor temperature and humidity.
- Collect sensor data using ESP32.
- Transmit data through MQTT.
- Process and store sensor readings.
- Generate temperature-related alerts.
- Display information through a web dashboard.
- Allow users to modify monitoring settings.
- Distinguish physical sensor readings from simulated data.

## 3. Technologies Used

### Hardware
- ESP32 Development Board
- DHT11 Temperature and Humidity Sensor
- Breadboard
- Jumper Wires

### Software
- Arduino IDE
- Python
- MQTT (Mosquitto)
- FastAPI
- SQLite
- HTML, CSS, and JavaScript
- Chart.js

## 4. System Architecture

The proposed data flow is:

DHT11 Sensor → ESP32 → MQTT Broker → Python Backend → SQLite Database → Web Dashboard

A separate simulation component generates test readings representing refrigerator conditions.

## 5. Main Features

- Temperature and humidity monitoring
- MQTT communication
- Historical data storage
- Warning and critical alerts
- Web-based monitoring dashboard
- Configurable temperature thresholds
- Physical and simulated data identification
- Device connection monitoring

## 6. Repository Structure

- `firmware/` – ESP32 firmware.
- `backend/` – Python backend and MQTT processing.
- `dashboard/` – Web dashboard files.
- `simulation/` – Refrigerator simulation.
- `database/` – Database schema and initialization.
- `documentation/` – Architecture and circuit diagrams.

## 7. Installation and Execution

Detailed installation and execution instructions will be provided after implementation.

## 8. Testing

The system will be evaluated using normal readings, temperature increases, warning conditions, critical conditions, recovery scenarios, and connection failures.

## 9. Limitations

The DHT11 sensor is used for educational demonstration purposes and is not a calibrated food-safety instrument.

Refrigerator conditions are simulated because a physical refrigerator is unavailable in the laboratory. Simulated readings will be clearly identified.

## 10. Academic Information

**Course:** Internet of Things (IoT)

**Project:** Smart Food Storage and Spoilage Risk Monitoring System

**Purpose:** University IoT course project.
