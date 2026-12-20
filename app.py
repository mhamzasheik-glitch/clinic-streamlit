# Clinic Appointment App (Streamlit UI). Chalayein: streamlit run app.py
from datetime import date

import streamlit as st

from logic import clean_number, free_times, send_whatsapp, sort_appointments
from storage import load, save

st.set_page_config(page_title="Shifa Clinic", page_icon="🩺")

doctors = load("doctors.json", {"Dr. M. Hamza Sheikh": "", "Dr. Bilal": "", "Dr. Sara": ""})   # dictionary
appointments = load("appointments.json", [])                                          # list

MY_NUMBER = "923170294594"                        # test ke liye mera WhatsApp number
for name in doctors:
    doctors[name] = doctors[name] or MY_NUMBER    # jis doctor ka number khali ho

st.title("🩺 Shifa Clinic")
st.caption("Apne doctor se aasani se time lein")

if "message" in st.session_state:
    st.info(st.session_state.pop("message"))

book_tab, list_tab, doctor_tab = st.tabs(["Book karein", "Appointments", "Doctor numbers"])

with book_tab:
    doctor = st.selectbox("Doctor", list(doctors))
    day = str(st.date_input("Date", min_value=date.today()))
    times = free_times(appointments, doctor, day)
    if not times:
        st.warning("Is din koi time khali nahi.")
    else:
        time = st.selectbox("Time", times)
        patient = st.text_input("Mareez ka naam")
        phone = st.text_input("Phone number")
        if st.button("Appointment book karein", type="primary"):
            if not patient.strip() or not phone.strip():
                st.error("Naam aur phone zaroori hain.")
            else:
                booking = {"doctor": doctor, "date": day, "time": time,
                           "patient": patient.strip(), "phone": phone.strip()}
                appointments.append(booking)
                save("appointments.json", appointments)
                with st.spinner("Message ja raha hai, keyboard na chherein..."):
                    result = send_whatsapp(doctors[doctor], booking, "Nayi appointment")
                st.session_state["message"] = "Appointment book ho gayi. " + result
                st.rerun()

with list_tab:
    search = st.text_input("Naam se search karein").lower()
    found = [a for a in sort_appointments(appointments) if search in a["patient"].lower()]
    if not found:
        st.write("Koi appointment nahi.")
    for i, a in enumerate(found):
        with st.container(border=True):
            st.markdown(f"**{a['date']} {a['time']}**, {a['doctor']}")
            st.text(f"{a['patient']} ({a['phone']})")
            if st.button("Cancel karein", key=f"cancel{i}"):
                appointments.remove(a)
                save("appointments.json", appointments)
                result = send_whatsapp(doctors[a["doctor"]], a, "Appointment CANCEL ho gayi")
                st.session_state["message"] = "Cancel ho gayi. " + result
                st.rerun()

with doctor_tab:
    name = st.selectbox("Doctor chunein", list(doctors))
    number = st.text_input("WhatsApp number (misal 03001234567)", value=doctors[name], key=f"num{name}")
    if st.button("Number save karein"):
        cleaned = clean_number(number)
        if cleaned.isdigit() and 11 <= len(cleaned) <= 15:
            doctors[name] = cleaned
            save("doctors.json", doctors)
            st.success(f"Save ho gaya: {cleaned}")
        else:
            st.error("Number ghalat hai.")
