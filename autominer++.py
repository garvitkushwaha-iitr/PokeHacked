import pyautogui as p
import keyboard as k
import time
import random

time.sleep(5)
while True:
    for i in range(3):
        k.release(' ')
        k.press('s')
        time.sleep(0.3)
        k.release('s')
        time.sleep(0.1)
        p.click(773,773, 2, 1)
        k.press('d')
        k.release('d')
        time.sleep(0.1)
        k.press(' ')
        time.sleep(random.randint(11,12))
    for i in range(3):
        k.release(' ')
        k.press('w')
        time.sleep(0.3)
        k.release('w')
        time.sleep(0.1)
        p.click(773,773, 2, 1)
        k.press('d')
        k.release('d')
        time.sleep(0.1)
        k.press(' ')
        time.sleep(random.randint(11,12))

