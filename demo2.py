import os
import time

width = 10
position = 0
direction = 1

while True:
    os.system("cls" if os.name == "nt" else "clear")

    print(" " * position + "SPIDER MOVING")
    print(" " * position + "/\\_/\\")
    print(" " * position + "( o o )")
    print(" " * position + " > ^ < ")

    time.sleep(0.05)

    position += direction

    if position == width or position == 0:
        direction *= -1