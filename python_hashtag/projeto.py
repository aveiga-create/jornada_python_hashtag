import pyautogui 
import time

pyautogui.PAUSE=0.3
pyautogui.press('win')
pyautogui.write('Chrome')
pyautogui.press('enter')
pyautogui.write('https://dlp.hashtagtreinamentos.com/python/intensivao/login')
pyautogui.press('enter')
time.sleep(3)
pyautogui.click(x=339, y=412)
pyautogui.write('email-corporativo@gmail.com')
pyautogui.press('tab')
pyautogui.write('Senhadificil')
pyautogui.press('tab')
pyautogui.press('enter')

import pandas


tabela = pandas.read_csv("python_hashtag/produtos.csv")

for linha in tabela.index:
    pyautogui.click(x=307, y=308)
    