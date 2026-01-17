import time

def slow_print(text):
    for ch in text:
        print(ch, end="", flush=True)
        time.sleep(0.04)
    print()

print("Initializing Spider System...")
time.sleep(1)

slow_print("Connecting to city network...")
time.sleep(1)

slow_print("Loading web shooters...")
time.sleep(1)

name = input("Enter your hero name: ")

slow_print("Welcome " + name)
slow_print("Great power comes with great responsibility")

print("\nChoose an action:")
print("1. Shoot web")
print("2. Climb wall")
print("3. Fight villain")

choice = input("Enter choice (1/2/3): ")

if choice == "1":
    slow_print("Web shot successful. Enemy trapped.")
elif choice == "2":
    slow_print("Wall climbing successful.")
elif choice == "3":
    slow_print("Villain defeated. City is safe.")
else:
    slow_print("Invalid choice.")

slow_print("Mission completed.")