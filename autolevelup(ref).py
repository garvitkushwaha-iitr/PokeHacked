import pyautogui as p
import time
import random
import keyboard as k

time.sleep(5)
while True:
    for i in range(2400):
        k.press('a')
        time.sleep(random.randint(1,2))
        k.release('a')
        p.click(773, 773, 2, 1)
        k.press('d')
        time.sleep(random.randint(1,2))
        k.release('d')
        p.click(773, 773, 2, 1)

'''
    p.press(143, 94)
    time.sleep(5)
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
    time.sleep(10)
    p.press('b')
'''
