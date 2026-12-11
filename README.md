1. **Overview**
   - The simulator sends data every 10 seconds with randomized data. Each file favors safe, caution, or unsafe conditions according to the following data.
- **Safety Status Logic:**
  - **Safe:** Ice ≥ 30cm AND Surface Temp ≤ -2°C
  - **Caution:** Ice ≥ 25cm AND Surface Temp ≤ 0°C
  - **Unsafe:** All other conditions
   - Technologies used (Python, Azure IoT SDK)
2. **Prerequisites**
     Requires python to run.
     Install the `azure-iot-device` library to simulate sensor data. Run the following command:
      ```
      pip install azure-iot-device
      ```
3. **Installation**
     Download and cd to repository folder.
4. **Configuration**
    Update `CONNECTION_STRING = "Your IoT Hub device connection string here"` with respective device connection string from Iot Hub.
5. **Usage**
    Run each with `python dl_sensor.py`, `python fa_sensor.py`, `python nac_sensor.py` in separate terminals.
6. **Code Structure**
   - `def main():` connects to the IoT Hub and tries
     - to run the def `get_telemetry():` function to write random data.
     - send it to `client`, the IoT Hub connection.
     - waits 10 seconds and repeats
   - `get_telemetry():` writes random values for ice thickness, surface temperature, external temperature, and snow accumulation
7. **Sensor Data Format**
   - JSON schema
   ```
     {
        "ice thickness": random.uniform(22.0, 42.0),
        "surface temperature": random.uniform(-11.0, 5.0),
        "external temperature": random.uniform(-20.0, 15.0),
        "snow accumulation": random.uniform(0.0, 50.0)
     }
   ```
   - Example output
   ```
     {
        "ice thickness": 33.128871632803026,
        "surface temperature": -6.066993187877465,
        "external temperature": -8.243613907092854,
        "snow accumulation": 43.08881075339593
     }
   ```
9. **Troubleshooting**
   - Ensure `CONNECTION_STRING` is set from IoT Hub device's connection string
