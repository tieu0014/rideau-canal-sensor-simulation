import time
import random
from azure.iot.device import IoTHubDeviceClient, Message

CONNECTION_STRING = "HostName=rtfinaliothub.azure-devices.net;DeviceId=fa_sensor;SharedAccessKey=Twt1XhsRMMxsL5PeVaDBci+CcPBStDBjo1KQMV6mDUk="

def get_telemetry():
    return {
        "ice thickness": random.uniform(20.0, 40.0),
        "surface temperature": random.uniform(-10.0, 8.0),
        "external temperature": random.uniform(-20.0, 15.0),
        "snow accumulation": random.uniform(0.0, 45.0)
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