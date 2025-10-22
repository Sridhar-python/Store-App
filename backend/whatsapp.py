import pywhatkit as kit
import datetime

def send_whatsapp_message(phone_no: str, message: str):
    """Send WhatsApp message via web.whatsapp.com"""
    now = datetime.datetime.now()
    hour = now.hour
    minute = now.minute + 2  # send after 2 minutes

    try:
        kit.sendwhatmsg(phone_no, message, hour, minute)
        print(f"✅ Message scheduled to {phone_no}: {message}")
    except Exception as e:
        print(f"❌ Error sending message: {e}")
