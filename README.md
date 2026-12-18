# 🌱 🌾 IoT-Enabled Smart Agriculture Monitoring System 📊 📈

A simulation-based smart irrigation system using Python, MQTT (Mosquitto) and Node-RED.

## ✨ Features
- Live soil moisture, temperature, humidity and light monitoring
- Automatic irrigation: pump ON below 35% soil moisture, OFF above 55%
- Manual pump override and auto/manual mode switch
- Alerts for low soil moisture (<20%) and high temperature (>38 C)
- CSV data logging

## 🏗️ Architecture
Simulated sensor node -> MQTT broker (Mosquitto) -> Node-RED (dashboard, rules, logging) -> pump command -> sensor node

| Topic | Direction | Payload |
|---|---|---|
| farm/node1/data | Node to dashboard | JSON: temp, hum, soil, light, pump |
| farm/node1/pump/set | Dashboard to node | ON or OFF |

## 🛠️ Requirements
- Python 3 and paho-mqtt (`pip install paho-mqtt`)
- Mosquitto MQTT broker
- Node.js, Node-RED and node-red-dashboard

## ▶️ How to run
1. Start Mosquitto.
2. Start Node-RED (`node-red`), import `smartfarm_flow.json` (menu > Import) and click Deploy.
3. Run `python simulator.py`
4. Open http://localhost:1880/ui

## 📸 Screenshots

### Node-RED flow
![Node-RED flow](images/flow.png)

### Dashboard: pump OFF
![Dashboard pump off](images/dashboard_pump_off.png)

### Dashboard: pump ON
![Dashboard pump on](images/dashboard_pump_on.png)

### Low soil-moisture alert
![Soil alert](images/alert_soil.png)

### High-temperature alert
![Temperature alert](images/alert_temp.png)

### Logged irrigation cycle
![Log file](images/log.png)

### Soil moisture trend
![Soil moisture chart](images/soil_chart.png)

## 📌 Results
The log confirms a full automatic cycle: soil moisture fell to 34.4%, the pump turned ON, soil rose to 55.4%, and the pump turned OFF.

## Note
Sensor data is simulated. Real hardware calibration and testing are future work.

## 👩‍💻 Author

**Yaswitha Kamakshi**
       [CSE]
- GitHub: [@yaswitha-kamakshi](https://github.com/yaswitha-kamakshi)
- LinkedIn: [www.linkedin.com/in/yaswitha-kamakshi-292b5242b]
- Email: [yaswithakamakshi.5pq@gmail.com]
