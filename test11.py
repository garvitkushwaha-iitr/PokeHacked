import pyautogui as p
import keyboard as k
import time
import random

def coord():
    x, y = p.position()
    return x,y

def autoclick():
    while True:
        time.sleep(60)
        p.click(773,773, 2, 1)

def automine():
    while True:
        time.sleep(random.randint(4, 7))
        k.press_and_release(' ')
autoclick()
automine()
