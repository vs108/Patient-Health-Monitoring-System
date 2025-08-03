from twilio.rest import Client

ACCOUNT_SID = "your_twilio_account_sid"
AUTH_TOKEN = "your_twilio_auth_token"
TWILIO_PHONE = "+1234567890"
EMERGENCY_CONTACT = "+919999999999"

client = Client(ACCOUNT_SID, AUTH_TOKEN)

def send_sms_alert(data):
    message_body = (
        f"ALERT: Patient readings critical!\n"
        f"Heart Rate: {data['heart_rate']} bpm\n"
        f"SpO2: {data['spo2']}%\n"
        f"Temp: {data['temperature']}°C"
    )
    message = client.messages.create(
        body=message_body,
        from_=TWILIO_PHONE,
        to=EMERGENCY_CONTACT
    )
    print("SMS sent:", message.sid)
