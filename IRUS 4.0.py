import keyboard
import mouse
import time
import random
import pyautogui
IRUS="on"
def Virus():
while True:
    while IRUS=="on":
        mouse.click()
        keyboard.write("IRUS VIRUS ")
        pyautogui.move(random.randint(1,100),random.randint(1,730))
        virus()
