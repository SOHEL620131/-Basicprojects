import os
import time

width = 70
pos = 0
direction = 1

for _ in range(300):   # animation duration
    os.system("cls" if os.name == "nt" else "clear")

    print(" " * pos + "SCORPION")
    print(" " * pos + "  _/\\_")
    print(" " * pos + " / o o \\")
    print(" " * pos + "<  ^_^  >")
    print(" " * pos + " \\_____/")
    print(" " * pos + "   ||||")
    print(" " * pos + "   ||||")

    time.sleep(0.06)

    pos += direction
    if pos == width or pos == 0:
        direction *= -1