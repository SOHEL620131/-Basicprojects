import os
import time
import msvcrt

width = 80
x = 20
y = 0
jump = 2
speed = 0.10

def clear():
    os.system("cls")

while True:
    if msvcrt.kbhit():
        key = msvcrt.getch().decode("utf-8").lower()

        if key == "a":
            x = max(0, x - 2)
        elif key == "d":
            x = min(width, x + 2)
        elif key == "w" and jump == 0:
            jump = 6
        elif key == "+":
            speed = max(0.01, speed - 0.01)
        elif key == "-":
            speed += 0.01
        elif key == "q":
            break

    clear()

    if jump > 0:
        y = jump
        jump -= 1
    elif y > 0:
        y -= 1

    for _ in range(y):
        print()

    print(" " * x + "SPIDER")
    print(" " * x + "/\\_/\\")
    print(" " * x + "( o o )")
    print(" " * x + " > ^ < ")

    print("\nSpeed:", round(speed, 2))
    print("Controls: A D W + - Q")

    time.sleep(speed)

print("Game Over")