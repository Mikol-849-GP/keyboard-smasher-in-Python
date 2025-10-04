import random, time
import pyautogui

start = time.time()
rage = False

while True:
    key = random.choice(['a','s','d','f','g','h','j','k','l','enter','space'])
    pyautogui.press(key)
    if random.random() < 0.01:
        pyautogui.hotkey('alt', 'f4')  # Rage mode trigger
        rage = True
    if rage and random.random() < 0.05:
        pyautogui.write("I am the keyboard now.")
    if time.time() - start > 60:
        print("Notepad opened? Probably.")
        break
