# Shifa Clinic: Doctor Appointment App

A small Python project built with **Streamlit**. Patients book an appointment with a doctor, and the doctor automatically gets a WhatsApp message about every booking and cancellation.

## Features

- Book an appointment (doctor, date, free time slot, patient name and phone)
- Already booked time slots are hidden, so double booking is not possible
- View all appointments sorted by date and time, and search by patient name
- Cancel an appointment
- Automatic WhatsApp message to the doctor on booking and on cancellation
- Save each doctor's WhatsApp number from the app
- Data is stored in local JSON files

## Python topics used

| Topic | Where it is used |
|---|---|
| Variables, conditions, loops | `app.py`, `logic.py` |
| Functions | every file |
| Lists and list methods | appointments list, `append`, `remove` |
| Tuples | `TIMES` (fixed time slots) |
| Dictionaries | doctors and their WhatsApp numbers, each booking |
| Sets | finding already booked times |
| Indexing and slicing | `clean_number()` |
| Recursion | `clean_number()` |
| Algorithms | bubble sort in `sort_appointments()`, search by name |
| Files | `storage.py` (JSON save and load) |
| Error handling | `try/except` in `storage.py` and `send_whatsapp()` |
| Modules | `logic.py` and `storage.py` imported in `app.py` |

## Project structure

```
clinic_streamlit/
├── app.py               Streamlit user interface
├── logic.py             time slots, sorting, WhatsApp sending
├── storage.py           saving and loading JSON files
├── test_whatsapp.py     sends one test WhatsApp message
├── requirements.txt     dependencies
├── doctors.json         created automatically
└── appointments.json    created automatically
```

## Setup (Windows)

1. Install Python 3 (tick "Add Python to PATH").
2. Open the project folder in VS Code, then open **Terminal > New Terminal**.
3. Create and activate a virtual environment:

```
python -m venv venv
venv\Scripts\activate
```

4. Install the dependencies:

```
python -m pip install -r requirements.txt
```

5. Run the app:

```
streamlit run app.py
```

The app opens at http://localhost:8501. Stop it with `Ctrl + C`.

On Mac or Linux use `python3 -m venv venv`, `source venv/bin/activate` and `pip install -r requirements.txt`.

## WhatsApp setup

1. Open https://web.whatsapp.com in your default browser and scan the QR code.
2. In the app, open the **Doctor numbers** tab and save a doctor's number (for example `03001234567`).
3. Book an appointment. The message is sent automatically, so do not touch the keyboard or mouse while it sends.

To test only the WhatsApp part, run `python test_whatsapp.py`.

## Dependencies

- streamlit
- pywhatkit
- pyautogui

## Notes

- This is a learning project and runs on one computer only.
- WhatsApp sending uses `pywhatkit`, an unofficial method that controls WhatsApp Web. WhatsApp may block numbers that use automation, so use it only with your own test numbers.
- `doctors.json` and `appointments.json` contain phone numbers, so they are listed in `.gitignore` and are not uploaded to GitHub.
