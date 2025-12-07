import pyautogui as p
import keyboard as k
import time
import random

def coord():
    x, y = p.position()
    return x,y

def autofight1():
    while True:
        time.sleep(random.randint(59, 62))
        p.click(773,773, 2, 1)

def automine():
    while True:
        time.sleep(random.randint(19,22))
        k.press_and_release(' ')

autofight1()
