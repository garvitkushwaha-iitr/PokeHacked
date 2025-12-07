import pyautogui as p
import time
import random
import keyboard as k

time.sleep(5)
while True:
    k.press('a')
    time.sleep(random.randint(1,2))
    k.release('a')
    k.press('d')
    time.sleep(random.randint(1,2))
    k.release('d')
