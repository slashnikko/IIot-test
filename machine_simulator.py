import time
import random
import sqlite3

conn = sqlite3.connect("machine.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS machine_data (
temperature REAL,
vibration REAL,
speed INTEGER,
timestamp REAL
)
""")

while True:

    temperature = random.uniform(60,100)
    vibration = random.uniform(0.1,1.5)
    speed = random.randint(900,1500)
    timestamp = time.time()

    cursor.execute("""
    INSERT INTO machine_data VALUES (?,?,?,?)
    """,(temperature,vibration,speed,timestamp))

    conn.commit()

    print("Machine Running")
    print("Temperature:", temperature)
    print("Vibration:", vibration)
    print("Speed:", speed)

    time.sleep(2)
