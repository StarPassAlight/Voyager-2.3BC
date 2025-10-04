# physics_calculations.py

# ฟังก์ชันคำนวณความเร็ว
def calculate_velocity(distance, time):
    if time == 0:
        return "เวลาไม่สามารถเป็น 0 ได้"
    velocity = distance / time
    return f"ความเร็วคือ {velocity} เมตร/วินาที"

# ฟังก์ชันคำนวณแรง
def calculate_force(mass, acceleration):
    force = mass * acceleration
    return f"แรงคือ {force} นิวตัน"

# ฟังก์ชันคำนวณพลังงานจลน์
def calculate_kinetic_energy(mass, velocity):
    kinetic_energy = 0.5 * mass * (velocity ** 2)
    return f"พลังงานจลน์คือ {kinetic_energy} จูล"
