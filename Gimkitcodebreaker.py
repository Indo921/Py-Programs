import random, pyautogui, keyboard, time
def hack():
    num = f"{random.randint(0, 999999):06}"
    change = str(num)
    pyautogui.typewrite(change)
    keyboard.press_and_release('enter')
    print(change)
while True:
    if keyboard.is_pressed('l'):
        time.sleep(0.01)
        hack()
