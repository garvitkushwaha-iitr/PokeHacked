import pyautogui as p
import time
import keyboard as k
import random

def n():
    b = random.randint(2,5)
    if b == 2:
        return 0.3
    if b == 3:
        return 0.4
    if b == 4:
        return 0.5
    if b == 5:
        return 0.6

while True:
    a = random.randint(3,4)
    if a == 3:
        k.press('w')
        time.sleep(n())
        k.release('w')
        k.press('d')
        time.sleep(n())
        k.release('d')
        k.press('s')
        time.sleep(n())
        k.release('s')
        k.press('a')
        time.sleep(n())
        k.release('a')
    if a == 4:
        k.press('w')
        time.sleep(n())
        k.release('w')
        k.press('a')
        time.sleep(n())
        k.release('a')
        k.press('s')
        time.sleep(n())
        k.release('s')
        k.press('d')
        time.sleep(n())
        k.release('d')
