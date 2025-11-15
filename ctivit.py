import random
import time

def read_room_temp():
    temp = random.uniform(20.0, 28.0)
    return round(temp, 2)

print("Room temperature monitor ready")
print("Press Ctrl and C to stop")

while True:
    temp = read_room_temp()
    print("Current room temperature:", temp, "C")
    time.sleep(2)
