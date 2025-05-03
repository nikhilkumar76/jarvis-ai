import speech_recognition as sr
import geocoder
import time

def get_location():
    g = geocoder.ip('me')
    return g.latlng

def listen_for_emergency(timeout=10):
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("🎤 Listening for emergency voice...")
        audio = r.listen(source, phrase_time_limit=timeout)
    try:
        text = r.recognize_google(audio)
        print(f"🗣 Detected voice: {text}")
        return text.lower(), audio
    except:
        print("❌ Could not recognize audio.")
        return "", None

def is_emergency_voice(text):
    EMERGENCY_KEYWORDS = ["help", "fire", "accident", "scream", "save me", "ambulance", "danger"]
    return any(word in text for word in EMERGENCY_KEYWORDS)

def emergency_protocol():
    text, audio = listen_for_emergency()
    if text and is_emergency_voice(text):
        print("🚨 Emergency detected!")
        location = get_location()
        print(f"📍 Location: {location}")
        SendSOS(text, location, audio)
    else:
        print("✅ No emergency detected.")

def SendSOS(message, location, audio):
    print("📤 Sending SOS to emergency services...")
    print(f"Message: {message}")
    print(f"Location: {location}")
    # Placeholder for actual integration (e.g., API, email, SMS)
    with open("emergency_log.txt", "a") as f:
        f.write(f"Time: {time.ctime()}\nMessage: {message}\nLocation: {location}\n\n")
    print("✅ SOS sent successfully.")
