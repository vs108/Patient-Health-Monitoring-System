import datetime
import Adafruit_DHT
import max30102
import time

DHT_SENSOR = Adafruit_DHT.DHT22
DHT_PIN = 4
m = max30102.MAX30102()

def read_max30102():
    try:
        red, ir = m.read_sequential()
        if len(ir) > 50:
            avg_ir = sum(ir[-50:]) / 50
            heart_rate = int(60 + (avg_ir % 40))
            spo2 = int(95 + (avg_ir % 5))
            return heart_rate, spo2
        else:
            return None, None
    except Exception as e:
        print("MAX30102 error:", e)
        return None, None

def read_dht22():
    humidity, temperature = Adafruit_DHT.read_retry(DHT_SENSOR, DHT_PIN)
    return round(temperature, 1) if temperature else None

def read_sensors():
    timestamp = datetime.datetime.utcnow().isoformat()
    heart_rate, spo2 = read_max30102()
    temperature = read_dht22()
    if heart_rate is None: heart_rate = 0
    if spo2 is None: spo2 = 0
    if temperature is None: temperature = 0
    return {
        "timestamp": timestamp,
        "heart_rate": heart_rate,
        "spo2": spo2,
        "temperature": temperature
    }
