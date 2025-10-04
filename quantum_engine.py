import pennylane as qml
from pennylane import numpy as np
import matplotlib.pyplot as plt
from matplotlib import rcParams

# 🔧 ตั้งค่าฟอนต์สำหรับรองรับภาษาไทย (เปลี่ยนชื่อฟอนต์ตามที่ติดตั้งไว้ในเครื่อง)
rcParams['font.family'] = 'Tahoma'  # ✅ ฟอนต์นี้มักมีใน Windows
# rcParams['font.family'] = 'TH Sarabun New'  # สำหรับฟอนต์ราชการ
# rcParams['font.family'] = 'Noto Sans Thai'  # ถ้าใช้ Google Colab หรือ Ubuntu


def plot_probabilities(probs, labels, filename):
    plt.figure(figsize=(6, 4))
    plt.bar(labels, probs, color="skyblue")
    plt.xlabel("สถานะควอนตัม (Basis States)")
    plt.ylabel("ความน่าจะเป็น (Probability)")
    plt.title("แผนภาพความน่าจะเป็นของสถานะควอนตัม")
    plt.tight_layout()
    plt.savefig(filename)
    plt.close()


def explain_simulation(title, formula, variables, explanation):
    return (
        f"🧠 {title}\n\n"
        f"📘 สูตรที่ใช้:\n{formula}\n\n"
        f"🔤 อธิบายตัวแปร:\n{variables}\n\n"
        f"📌 วิธีคำนวณ:\n{explanation}"
    )


def bell_state():
    title = "สถานะ Bell (Entangled State)"
    formula = "|Φ⁺⟩ = (|00⟩ + |11⟩) / √2"
    variables = "• |00⟩, |11⟩ คือสถานะพื้นฐานของคิวบิต\n• √2 เป็นค่าปกติสำหรับ normalization"
    explanation = (
        "1. เริ่มจากสถานะ |00⟩\n"
        "2. ใช้ประตู Hadamard กับคิวบิตที่ 0 → สร้าง superposition\n"
        "3. ใช้ CNOT (ควบคุมคิวบิต 0 → คิวบิต 1) → เชื่อม entangle\n"
        "4. สถานะผลลัพธ์คือ Bell state แบบ Φ⁺"
    )

    dev = qml.device("default.qubit", wires=2)

    @qml.qnode(dev)
    def circuit():
        qml.Hadamard(wires=0)
        qml.CNOT(wires=[0, 1])
        return qml.probs(wires=[0, 1])

    probs = circuit()
    labels = ['00', '01', '10', '11']
    filename = ".venv/bell_state_probs.png"
    plot_probabilities(probs, labels, filename)
    description = explain_simulation(title, formula, variables, explanation)
    readable_probs = ", ".join([f"{label}: {p:.2f}" for label, p in zip(labels, probs)])

    return f"{description}\n\n📊 ความน่าจะเป็น: {readable_probs}\n📷 แสดงกราฟจากไฟล์ '{filename}'", filename


def superposition_state():
    title = "สถานะ Superposition (1 คิวบิต)"
    formula = "|ψ⟩ = H|0⟩ = (|0⟩ + |1⟩) / √2"
    variables = "• H คือประตู Hadamard\n• |0⟩, |1⟩ คือสถานะพื้นฐานของคิวบิต"
    explanation = (
        "1. เริ่มจากคิวบิตในสถานะ |0⟩\n"
        "2. ใช้ประตู Hadamard → สร้าง superposition ระหว่าง |0⟩ และ |1⟩"
    )

    dev = qml.device("default.qubit", wires=1)

    @qml.qnode(dev)
    def circuit():
        qml.Hadamard(wires=0)
        return qml.probs(wires=0)

    probs = circuit()
    labels = ['0', '1']
    filename = "superposition_state_probs.png"
    plot_probabilities(probs, labels, filename)
    description = explain_simulation(title, formula, variables, explanation)
    readable_probs = ", ".join([f"{label}: {p:.2f}" for label, p in zip(labels, probs)])

    return f"{description}\n\n📊 ความน่าจะเป็น: {readable_probs}\n📷 แสดงกราฟจากไฟล์ '{filename}'", filename


def ghz_state():
    title = "สถานะ GHZ (Greenberger–Horne–Zeilinger)"
    formula = "|GHZ⟩ = (|000⟩ + |111⟩) / √2"
    variables = "• |000⟩ และ |111⟩ คือสถานะร่วมของ 3 คิวบิต\n• ใช้ 2 CNOT และ 1 Hadamard"
    explanation = (
        "1. เริ่มจากสถานะ |000⟩\n"
        "2. ใช้ Hadamard กับคิวบิตแรก → สร้าง superposition\n"
        "3. ใช้ CNOT จากคิวบิต 0 → 1 และจาก 0 → 2 → สร้าง entangled state"
    )

    dev = qml.device("default.qubit", wires=3)

    @qml.qnode(dev)
    def circuit():
        qml.Hadamard(wires=0)
        qml.CNOT(wires=[0, 1])
        qml.CNOT(wires=[0, 2])
        return qml.probs(wires=[0, 1, 2])

    probs = circuit()
    labels = [f"{i:03b}" for i in range(8)]
    filename = "ghz_state_probs.png"
    plot_probabilities(probs, labels, filename)
    description = explain_simulation(title, formula, variables, explanation)
    readable_probs = ", ".join([f"{label}: {p:.2f}" for label, p in zip(labels, probs)])

    return f"{description}\n\n📊 ความน่าจะเป็น: {readable_probs}\n📷 แสดงกราฟจากไฟล์ '{filename}'", filename
