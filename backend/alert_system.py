
import sqlite3
from backend.database import get_settings, save_alert, DB_NAME

# Tracks the previous condition to prevent repeated alerts
previous_level = "NORMAL"


def resolve_active_alerts():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE alerts
        SET status = 'RESOLVED'
        WHERE status = 'ACTIVE'
    """)

    conn.commit()
    conn.close()


def check_temperature(device_id, temperature):
    global previous_level

    settings = get_settings()

    warning_temp = settings[0]
    critical_temp = settings[1]

    if temperature >= critical_temp:
        current_level = "CRITICAL"
        message = (
            f"Critical temperature detected: "
            f"{temperature}°C"
        )

    elif temperature >= warning_temp:
        current_level = "WARNING"
        message = (
            f"Temperature is above the warning threshold: "
            f"{temperature}°C"
        )

    else:
        current_level = "NORMAL"
        message = "Temperature is within the normal range."

    # Create an alert only when the condition changes
    if current_level != previous_level:

        if current_level in ["WARNING", "CRITICAL"]:
            save_alert(
                device_id,
                current_level,
                message
            )

        elif current_level == "NORMAL":
            resolve_active_alerts()

        previous_level = current_level

    return {
        "device_id": device_id,
        "temperature": temperature,
        "level": current_level,
        "message": message
    }
