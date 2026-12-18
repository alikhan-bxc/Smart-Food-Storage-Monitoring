
const API_BASE = "http://127.0.0.1:8000";

let temperatureChart;
let humidityChart;

// Initialize charts
function initializeCharts() {
    const tempContext = document
        .getElementById("temperatureChart")
        .getContext("2d");

    const humidityContext = document
        .getElementById("humidityChart")
        .getContext("2d");

    temperatureChart = new Chart(tempContext, {
        type: "line",
        data: {
            labels: [],
            datasets: [{
                label: "Temperature (°C)",
                data: [],
                borderColor: "#2563eb",
                tension: 0.3
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: true
        }
    });

    humidityChart = new Chart(humidityContext, {
        type: "line",
        data: {
            labels: [],
            datasets: [{
                label: "Humidity (%)",
                data: [],
                borderColor: "#16a34a",
                tension: 0.3
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: true
        }
    });
}


// Fetch latest sensor reading
async function loadLatestReading() {
    try {
        const response = await fetch(
            `${API_BASE}/api/readings/latest`
        );

        if (!response.ok) {
            throw new Error("Backend unavailable");
        }

        const data = await response.json();

        if (data.temperature === undefined) {
            throw new Error("No sensor readings available");
        }

        document.getElementById("temperature").textContent =
            `${data.temperature} °C`;

        document.getElementById("humidity").textContent =
            `${data.humidity} %`;

        document.getElementById("dataSource").textContent =
            data.source;

        const warning = Number(
            document.getElementById("warningTemp").value
        );

        const critical = Number(
            document.getElementById("criticalTemp").value
        );

        let condition = "NORMAL";

        if (data.temperature >= critical) {
            condition = "CRITICAL";
        } else if (data.temperature >= warning) {
            condition = "WARNING";
        }

        document.getElementById("condition").textContent =
            condition;

        const status = document.getElementById("deviceStatus");

        status.textContent = "Online";
        status.className = "status online";

    } catch (error) {
        const status = document.getElementById("deviceStatus");

        status.textContent = "Offline";
        status.className = "status offline";

        console.error(error);
    }
}


// Fetch historical readings
async function loadHistory() {
    try {
        const response = await fetch(
            `${API_BASE}/api/readings/history?limit=30`
        );

        if (!response.ok) {
            throw new Error("Could not load history");
        }

        const readings = await response.json();

        readings.reverse();

        const labels = readings.map(item =>
            new Date(item.timestamp).toLocaleTimeString()
        );

        const temperatures = readings.map(item =>
            item.temperature
        );

        const humidities = readings.map(item =>
            item.humidity
        );

        temperatureChart.data.labels = labels;
        temperatureChart.data.datasets[0].data = temperatures;
        temperatureChart.update();

        humidityChart.data.labels = labels;
        humidityChart.data.datasets[0].data = humidities;
        humidityChart.update();

    } catch (error) {
        console.error("History error:", error);
    }
}


// Fetch alerts
async function loadAlerts() {
    try {
        const response = await fetch(
            `${API_BASE}/api/alerts`
        );

        if (!response.ok) {
            throw new Error("Could not load alerts");
        }

        const alerts = await response.json();

        const container = document.getElementById("alerts");
        container.replaceChildren();

        if (alerts.length === 0) {
            container.textContent = "No alerts available.";
            return;
        }

        alerts.slice(0, 10).forEach(alert => {
            const item = document.createElement("div");

            item.className = `alert-item ${alert.level}`;

            const heading = document.createElement("strong");
            heading.textContent = `${alert.level} - ${alert.status}`;

            const message = document.createElement("p");
            message.textContent = alert.message;

            const time = document.createElement("small");
            time.textContent = new Date(
                alert.timestamp
            ).toLocaleString();

            item.append(heading, message, time);
            container.appendChild(item);
        });

    } catch (error) {
        console.error("Alert error:", error);
    }
}


// Load temperature settings
async function loadSettings() {
    try {
        const response = await fetch(
            `${API_BASE}/api/settings`
        );

        if (!response.ok) {
            throw new Error("Could not load settings");
        }

        const data = await response.json();

        document.getElementById("warningTemp").value =
            data.warning_temperature;

        document.getElementById("criticalTemp").value =
            data.critical_temperature;

    } catch (error) {
        console.error("Settings error:", error);
    }
}


// Update temperature settings
async function updateSettings() {
    const warning = Number(
        document.getElementById("warningTemp").value
    );

    const critical = Number(
        document.getElementById("criticalTemp").value
    );

    const message = document.getElementById("settingsMessage");

    if (
        !Number.isFinite(warning) ||
        !Number.isFinite(critical) ||
        warning < -40 ||
        critical > 80 ||
        warning >= critical
    ) {
        message.textContent = "Enter valid temperature thresholds.";
        return;
    }

    try {
        const response = await fetch(
            `${API_BASE}/api/settings`,
            {
                method: "PUT",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({
                    warning_temperature: warning,
                    critical_temperature: critical
                })
            }
        );

        const result = await response.json();

        if (!response.ok) {
            throw new Error(result.detail || "Update failed");
        }

        message.textContent = "Settings updated successfully.";

        await refreshDashboard();

    } catch (error) {
        message.textContent = error.message;
    }
}


// Refresh dashboard data
async function refreshDashboard() {
    await Promise.all([
        loadLatestReading(),
        loadHistory(),
        loadAlerts()
    ]);
}


// Start dashboard
async function startDashboard() {
    initializeCharts();

    await loadSettings();
    await refreshDashboard();

    setInterval(refreshDashboard, 3000);
}

startDashboard();
