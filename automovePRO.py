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

time.sleep(5)
while True:
    p.click(32, 1046)
    time.sleep(1)
    p.click(870, 514)
    time.sleep(10)
    p.click(146, 18)
    time.sleep(10)
    p.click(1212, 493)
    user = 'supergk'
    for i in user:
        p.press(i)
    time.sleep(1)
    p.click(1195, 595)
    pswrd = 'bkxpswrd2947'
    for j in pswrd:
        p.press(j)
    time.sleep(2)
    p.click(1231, 922)

    time.sleep(5)
    
    k.press_and_release('b')
    for i in range(1000):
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
            p.click(773,773,2,0.01)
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
            p.click(773,773,2,0.01)

    p.click(1883, 19)
    time.sleep(10)
