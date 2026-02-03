import keyboard
import mouse
import time
while True:
    while keyboard.is_pressed("`"):
        mouse.click()
        time.sleep(0.05)
