import pyautogui as p
import keyboard as k
import time
import random

def coord():
    x, y = p.position()
    return x,y

def autofight2():
    while True:
        p.click()
        a = random.randint(1,2)
        if a == 1:
            time.sleep(0.5)
        if a == 2:
            time.sleep(1)

def automine():
    while True:
        time.sleep(random.randint(19,22))
        k.press_and_release(' ')

time.sleep(10)
autofight2()
