import keyboard,mouse,time,pyautogui
import mouse
import time
import random
import pyautogui
pyautogui.FAILSAFE=False
IRUS="on"
while True:
    while IRUS=="on":
        mouse.click()
        keyboard.write("IRUS VIRUS! ")
        pyautogui.move(random.randint(1,100),random.randint(1,730))
