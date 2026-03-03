import sqlite3
import time

conn = sqlite3.connect("machine.db")
cursor = conn.cursor()

while True:

    cursor.execute("""
    SELECT * FROM machine_data
    ORDER BY timestamp DESC
    LIMIT 1
    """)

    data = cursor.fetchone()

    temperature = data[0]
    vibration = data[1]
    speed = data[2]

    print("\n--- MACHINE STATUS ---")

    print("Temperature:", temperature)
    print("Vibration:", vibration)
    print("Speed:", speed)

    if temperature > 90:

        print("⚠ WARNING: Machine Overheating")

    if vibration > 1.2:

        print("⚠ WARNING: Machine Damage Risk")

    time.sleep(2)

health = 100

if temperature > 90:
 health -= 40

if vibration > 1.2:
 health -= 40

print("Health Score:", health)
