from whatsapp import send_whatsapp_message

def generate_bill(customer_name, phone_no, amount):
    bill_message = f"Hi {customer_name}, your total bill is ₹{amount}. Thank you for shopping with us!"
    send_whatsapp_message(phone_no, bill_message)
    return {"customer": customer_name, "amount": amount, "status": "Message sent"}
