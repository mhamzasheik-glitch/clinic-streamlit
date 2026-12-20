# App ka asal kaam (UI se alag)
TIMES = ("10:00", "10:30", "11:00", "17:00", "17:30", "18:00")   # tuple


def clean_number(number):
    """0300... ya +92... ko 92300... banata hai (recursion aur slicing)."""
    number = number.replace(" ", "").replace("-", "")
    if number.startswith("+"):
        return clean_number(number[1:])
    if number.startswith("00"):
        return clean_number(number[2:])
    if number.startswith("0"):
        return "92" + number[1:]
    return number


def free_times(appointments, doctor, day):
    booked = {a["time"] for a in appointments                 # set
              if a["doctor"] == doctor and a["date"] == day}
    return [t for t in TIMES if t not in booked]


def sort_appointments(appointments):
    """Bubble sort: date aur time ke hisaab se."""
    items = appointments[:]
    for end in range(len(items) - 1, 0, -1):
        for i in range(end):
            if (items[i]["date"], items[i]["time"]) > (items[i + 1]["date"], items[i + 1]["time"]):
                items[i], items[i + 1] = items[i + 1], items[i]
    return items


def send_whatsapp(number, booking, title):
    """Message auto send karta hai. Natija text mein wapas deta hai."""
    if not number:
        return "Doctor ka WhatsApp number save nahi hai, message nahi gaya."
    text = (f"{title}\nDoctor: {booking['doctor']}\nMareez: {booking['patient']}\nPhone: {booking['phone']}\n"
            f"Date: {booking['date']}\nTime: {booking['time']}")
    try:
        import pywhatkit
        import pyautogui
        pywhatkit.sendwhatmsg_instantly("+" + number, text, wait_time=20)
        pyautogui.press("enter")
        return "WhatsApp message bhejne ki koshish ho gayi, WhatsApp mein check karein."
    except Exception as error:
        return f"Message nahi gaya: {error}"
