import time
import random
from azure.iot.device import IoTHubDeviceClient, Message

CONNECTION_STRING = "HostName=rtfinaliothub.azure-devices.net;DeviceId=nac_sensor;SharedAccessKey=dWD5/Sl68G3tprrq/fFNrP+IiDRYfhp+3fctaq4U24Q="

def get_telemetry():
    return {
        "ice thickness": random.uniform(20.0, 38.0),
        "surface temperature": random.uniform(-10.0, 10.0),
        "external temperature": random.uniform(-20.0, 20.0),
        "snow accumulation": random.uniform(0.0, 40.0)
    }

def main():
    client = IoTHubDeviceClient.create_from_connection_string(CONNECTION_STRING)

    print("Sending telemetry to IoT Hub...")
    try:
        while True:
            telemetry = get_telemetry()
            message = Message(str(telemetry))
            client.send_message(message)
            print(f"Sent message: {message}")
            time.sleep(10)
    except KeyboardInterrupt:
        print("Stopped sending messages.")
    finally:
        client.disconnect()

if __name__ == "__main__":
    main()