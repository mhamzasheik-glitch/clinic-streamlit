# Sirf WhatsApp check karne ke liye: python test_whatsapp.py
from logic import send_whatsapp

booking = {"doctor": "Dr. M. Hamza Sheikh", "patient": "Test Mareez", "phone": "03000000000",
           "date": "2026-12-15", "time": "10:00"}
print(send_whatsapp("923170294594", booking, "Nayi appointment (TEST)"))
