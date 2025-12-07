import pyautogui as p
import time
import random
import keyboard as k

time.sleep(5)
while True:
    k.press('w')
    time.sleep(random.randint(1,2))
    k.release('w')
    k.press('s')
    time.sleep(random.randint(1,2))
    k.release('s')
