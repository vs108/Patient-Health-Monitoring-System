import RPi.GPIO as GPIO
import time
from sms_alert import send_sms_alert

BUZZER_PIN = 18
GPIO.setmode(GPIO.BCM)
GPIO.setup(BUZZER_PIN, GPIO.OUT)

last_alert_time = 0
alert_interval = 60

def check_alerts(data):
    global last_alert_time
    alert = (
        data['heart_rate'] > 110 or
        data['spo2'] < 90 or
        data['temperature'] > 39
    )
    GPIO.output(BUZZER_PIN, GPIO.HIGH if alert else GPIO.LOW)
    if alert and (time.time() - last_alert_time > alert_interval):
        send_sms_alert(data)
        last_alert_time = time.time()
    return alert
