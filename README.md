Clinic Appointment App
Project structure
clinic_streamlit/
├── app.py             Streamlit UI
├── logic.py           slots, sorting, WhatsApp
├── storage.py         files save aur load
└── requirements.txt   dependencies
doctors.json aur appointments.json khud ban jati hain.
Setup (VS Code terminal, Windows)
python -m venv venv
venv\Scripts\activate
python -m pip install -r requirements.txt
streamlit run app.py
Agar activate par "running scripts is disabled" aaye:
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
Mac ya Linux par:
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
App http://localhost:8501 par khulti hai. Band karne ke liye Ctrl+C.
WhatsApp
Default browser mein web.whatsapp.com kholein aur QR scan karein.
"Doctor numbers" tab mein number save karein.
Booking ya cancel par message auto jata hai. Us waqt keyboard aur mouse na chherein.
Ye unofficial tareeqa hai (number block ho sakta hai), sirf apne test numbers se demo karein. Ye app usi computer par chalti hai jahan WhatsApp Web login hai.
