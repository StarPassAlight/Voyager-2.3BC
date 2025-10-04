# main.py

import speech_recognition as sr
from transformers import pipeline
from deep_translator import GoogleTranslator
from gtts import gTTS
import playsound
import os
from PIL import Image
import tkinter as tk
from tkinter import simpledialog

from knowledge_base import search_knowledge, add_knowledge
from web_search import web_search_and_summarize
from quantum_engine import bell_state, superposition_state, ghz_state
from physics_calculations import calculate_velocity, calculate_force, calculate_kinetic_energy

# โหลดโมเดล Flan-T5
generator = pipeline("text2text-generation", model="google/flan-t5-large", device="cpu")

# รหัสผ่านเพื่อเรียกใช้ฟังก์ชัน
quantum_password = "แมวในกล่อง"
physics_password = "คำนวณฟิสิกส์เรื่อง"

def listen():
    """ฟังเสียงผู้ใช้และแปลงเป็นข้อความ"""
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("🎤 กำลังฟัง...")
        recognizer.adjust_for_ambient_noise(source, duration=1)
        try:
            audio = recognizer.listen(source, timeout=10, phrase_time_limit=10)
            print("🎧 ประมวลผลเสียง...")
            text = recognizer.recognize_google(audio, language="th-TH")
            print(f"🗣️ คุณพูดว่า: {text}")
            return text
        except sr.UnknownValueError:
            print("😵 ฟังไม่ชัดเจนเลย ขอใหม่อีกครั้งนะ")
        except sr.RequestError:
            print("🚫 มีปัญหากับ Google API")
    return None

def ask_number_gui(prompt_text):
    root = tk.Tk()
    root.withdraw()
    try:
        user_input = simpledialog.askstring("กรอกตัวเลข", prompt_text)
        return float(user_input)
    except (ValueError, TypeError):
        return ask_number_gui(prompt_text)

def get_number_from_user(prompt_text):
    speak(prompt_text)
    fail_count = 0
    while True:
        text = listen()
        if text is not None:
            try:
                return float(text)
            except ValueError:
                fail_count += 1
                speak("ขอเป็นตัวเลขนะครับ ลองใหม่อีกครั้ง")
        else:
            fail_count += 1

        if fail_count >= 2:
            speak("กรุณากรอกตัวเลขในหน้าต่างที่แสดงขึ้นมานะครับ")
            return ask_number_gui(prompt_text)

def generate_response(user_input):
    """สร้างคำตอบจากข้อความของผู้ใช้"""
    if user_input is None:
        return None

    if "หยุด" in user_input or "พอแล้ว" in user_input:
        return "ขอบคุณที่ใช้บริการนะครับ ไว้เจอกันใหม่!"

    if quantum_password in user_input:
        return quantum_operations(user_input)

    if physics_password in user_input:
        return physics_operations(user_input)

    known_answer = search_knowledge(user_input)
    if known_answer:
        print("📚 ตอบจากความรู้ที่เคยจดจำไว้")
        return known_answer

    english_input = GoogleTranslator(source='th', target='en').translate(user_input)
    print(f"🔁 แปลเป็นอังกฤษ: {english_input}")

    print("🌐 ค้นหาข้อมูลจากเว็บ...")
    web_summary = web_search_and_summarize(english_input)
    if web_summary:
        print("📄 สรุปจากเว็บ:", web_summary)
        thai_web_summary = GoogleTranslator(source='en', target='th').translate(web_summary)
        add_knowledge(user_input, thai_web_summary)
        return thai_web_summary

    prompt = f"Answer the following question clearly and naturally: {english_input}"
    response = generator(prompt, max_length=200, num_return_sequences=1, truncation=True)
    english_output = response[0]['generated_text'].strip()
    print(f"🧠 AI ตอบ (อังกฤษ): {english_output}")

    thai_output = GoogleTranslator(source='en', target='th').translate(english_output)
    add_knowledge(user_input, thai_output)
    return thai_output

def quantum_operations(user_input):
    """เรียกใช้งานฟังก์ชันควอนตัมและแสดงภาพประกอบ"""
    if "superposition" in user_input:
        desc, img_file = superposition_state()
    elif "GHZ" in user_input:
        desc, img_file = ghz_state()
    elif "เบล" in user_input:
        desc, img_file = bell_state()
    else:
        return "❌ ไม่พบคำสั่งควอนตัมที่ถูกต้อง"

    try:
        img = Image.open(img_file)
        img.show()
    except Exception as e:
        print(f"⚠️ ไม่สามารถแสดงภาพได้: {e}")

    return desc

def physics_operations(user_input):
    """เรียกใช้งานฟังก์ชันฟิสิกส์"""
    if "ความเร็ว" in user_input:
        distance = get_number_from_user("ระยะทางเป็นกี่เมตรครับ")
        time = get_number_from_user("ใช้เวลากี่วินาทีครับ")
        return calculate_velocity(distance, time)
    elif "แรง" in user_input:
        mass = get_number_from_user("มวลเป็นกี่กิโลกรัมครับ")
        acc = get_number_from_user("ความเร่งเป็นเท่าไหร่ครับ")
        return calculate_force(mass, acc)
    elif "พลังงานจลน์" in user_input:
        mass = get_number_from_user("มวลเป็นกี่กิโลกรัมครับ")
        velocity = get_number_from_user("ความเร็วเป็นเท่าไหร่ครับ")
        return calculate_kinetic_energy(mass, velocity)
    else:
        return "❌ ไม่พบคำสั่งฟิสิกส์ที่ถูกต้อง"

def speak(text):
    """พูดคำตอบออกมาเสียง"""
    if not text.strip():
        print("😶 ไม่มีข้อความให้พูด")
        return

    tts = gTTS(text=text, lang='th')
    filename = "temp.mp3"
    tts.save(filename)
    playsound.playsound(filename)
    os.remove(filename)
    print("🔊 พูดจบแล้ว")

def main():
    """ฟังก์ชันหลัก"""
    while True:
        user_text = listen()
        if user_text is None:
            continue

        thai_reply = generate_response(user_text)
        if thai_reply:
            speak(thai_reply)

        if "หยุด" in user_text or "พอแล้ว" in user_text:
            break

        print("✨ พร้อมฟังรอบต่อไปแล้ว ✨")

if __name__ == "__main__":
    main()
