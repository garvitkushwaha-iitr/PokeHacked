import pyautogui as p
import keyboard as k
import time
import random

def automine():
    while True:
        time.sleep(random.randint(25,30))
        k.press_and_release(' ')
        p.click(773,773, 2, 1)

automine()
