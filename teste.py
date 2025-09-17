import pyautogui 
import time

pyautogui.PAUSE=0.5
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
    codigo = tabela.loc[linha,'codigo']
    pyautogui.click(x=307, y=308)
    pyautogui.write(codigo)
    pyautogui.press('tab')
    marca = tabela.loc[linha,'marca']
    pyautogui.write(marca)
    pyautogui.press('tab')
    tipo = tabela.loc[linha,'tipo']
    pyautogui.write(tipo)
    pyautogui.press('tab')
    categoria = str(tabela.loc[linha,'categoria'])
    pyautogui.write(categoria)
    pyautogui.press('tab')
    preco_unitario = str(tabela.loc[linha,'preco_unitario'])
    pyautogui.write(preco_unitario)
    pyautogui.press('tab')
    custo = str(tabela.loc[linha,'custo'])
    pyautogui.write(custo)
    pyautogui.press('tab')
    obs = tabela.loc[linha,'obs']
    if pandas.notna(obs):
        pyautogui.write(str(obs))
    pyautogui.press('tab')
    pyautogui.press('enter')