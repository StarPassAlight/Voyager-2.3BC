# knowledge_base.py

import json
import os

KNOWLEDGE_FILE = ".venv/knowledge.json"

# โหลดฐานข้อมูล ถ้ายังไม่มีให้เริ่มด้วย dict เปล่า
if os.path.exists(KNOWLEDGE_FILE):
    with open(KNOWLEDGE_FILE, "r", encoding="utf-8") as f:
        knowledge = json.load(f)
else:
    knowledge = {}

def search_knowledge(query):
    """ค้นหาความรู้จากคำถามที่เคยเจอ"""
    return knowledge.get(query)

def add_knowledge(question, answer):
    """เพิ่มคำถาม/คำตอบเข้าไปในฐานความรู้ และบันทึกลงไฟล์"""
    knowledge[question] = answer
    with open(KNOWLEDGE_FILE, "w", encoding="utf-8") as f:
        json.dump(knowledge, f, ensure_ascii=False, indent=2)
    print("✅ บันทึกความรู้ใหม่แล้ว")
