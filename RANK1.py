import time
from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
import pyautogui as p
import random

chrome_options = Options()
d = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=chrome_options)
d.maximize_window()

d.get('https://poke-nexus.com')
time.sleep(5)
d.find_element(By.ID, 'playnow').click()
d.find_element(By.ID, 'user').send_keys('Garvit2947')
d.find_element(By.ID, 'passwrd').send_keys('pokemonmaster')
d.find_element(By.CLASS_NAME, 'btn').click()
time.sleep(5)
d.find_element(By.ID, 'playnowbutton').click()
#p.click(1880, 166)
time.sleep(60)
#p.click(1346, 574)

actions = ActionChains(d)
'''p.click(1195,595)
time.sleep(1)
actions.move_by_offset(1168, 578).click().perform()
actions.send_keys('Garvit2947').perform()'''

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

actions.key_down('b').key_up('b').perform()
while True:
    actions.key_down('w').perform()
    time.sleep(random.randint(1,2))
    actions.key_up('w').perform()
    actions.send_keys('1').send_keys('1').perform()
    actions.key_down('s').perform()
    time.sleep(random.randint(1,2))
    actions.key_up('s').perform()
    actions.send_keys('1').send_keys('1').perform()
