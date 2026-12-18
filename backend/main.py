
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from backend.database import (
    initialize_database,
    get_latest_reading,
    get_reading_history,
    get_alerts,
    get_settings,
    update_settings
)

from backend.mqtt_client import start_mqtt


mqtt_client = None


@asynccontextmanager
async def lifespan(app: FastAPI):
    global mqtt_client

    initialize_database()
    print("Database initialized.")

    mqtt_client = start_mqtt()
    print("MQTT receiver started.")

    yield

    if mqtt_client:
        mqtt_client.loop_stop()
        mqtt_client.disconnect()


app = FastAPI(
    title="Smart Food Storage Monitoring API",
    description="IoT-based food storage monitoring system",
    version="1.0.0",
    lifespan=lifespan
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"]
)


@app.get("/")
def home():
    return {
        "message": "Smart Food Storage Monitoring API",
        "status": "running"
    }


@app.get("/api/readings/latest")
def latest_reading():
    reading = get_latest_reading()

    if reading is None:
        return {"message": "No readings available"}

    return {
        "id": reading[0],
        "device_id": reading[1],
        "temperature": reading[2],
        "humidity": reading[3],
        "source": reading[4],
        "timestamp": reading[5]
    }


@app.get("/api/readings/history")
def reading_history(limit: int = 100):
    if not 1 <= limit <= 1000:
        raise HTTPException(
            status_code=400,
            detail="Limit must be between 1 and 1000"
        )

    readings = get_reading_history(limit)

    return [
        {
            "id": row[0],
            "device_id": row[1],
            "temperature": row[2],
            "humidity": row[3],
            "source": row[4],
            "timestamp": row[5]
        }
        for row in readings
    ]


@app.get("/api/alerts")
def alerts():
    results = get_alerts()

    return [
        {
            "id": row[0],
            "device_id": row[1],
            "level": row[2],
            "message": row[3],
            "status": row[4],
            "timestamp": row[5]
        }
        for row in results
    ]


@app.get("/api/settings")
def settings():
    result = get_settings()

    return {
        "warning_temperature": result[0],
        "critical_temperature": result[1]
    }


@app.put("/api/settings")
def change_settings(data: dict):
    try:
        warning = float(data["warning_temperature"])
        critical = float(data["critical_temperature"])

        if not (-40 <= warning < critical <= 80):
            raise ValueError("Invalid temperature thresholds")

        update_settings(warning, critical)

        return {
            "message": "Settings updated successfully",
            "warning_temperature": warning,
            "critical_temperature": critical
        }

    except (KeyError, TypeError, ValueError) as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )
