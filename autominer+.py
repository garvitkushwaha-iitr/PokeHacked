import pyautogui as p
import keyboard as k
import time
import random


while True:
    time.sleep(random.randint(14,15))
    k.release(' ')
    k.press_and_release('w')
    time.sleep(0.5)
    k.press(' ')
    time.sleep(random.randint(14,15))
    k.release(' ')
    k.press_and_release('a')
    time.sleep(0.5)
    k.press(' ')
    p.click(773,773, 2, 1)
