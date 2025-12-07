import pyautogui as p
import time
import keyboard as k
import random

time.sleep(5)
while True:
    p.click(32, 1046)
    time.sleep(1)
    p.click(870, 514)
    time.sleep(10)
    p.click(146, 18)
    time.sleep(20)
    p.click(1212, 493)
    user = 'Garvit2947'
    for i in user:
        p.press(i)
    time.sleep(2)
    p.click(1195, 595)
    pswrd = 'pokemonmaster'
    for j in pswrd:
        p.press(j)
    time.sleep(2)
    p.click(1231, 922)

    time.sleep(2)

    for i in range(360):
        time.sleep(random.randint(12,15))
        p.click(773,733, 2, 1)
        k.release(' ')
        time.sleep(5)
        k.press_and_release('s')
        time.sleep(0.5)
        k.press(' ')
        time.sleep(random.randint(12,15))
        p.click(773,733, 2, 1)
        k.release(' ')
        time.sleep(5)
        k.press_and_release('a')
        time.sleep(0.5)
        k.press(' ')

    p.click(1883, 19)
    time.sleep(10)
    
