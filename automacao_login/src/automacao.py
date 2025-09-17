import pyautogui
import time
import pandas as pd
from utils import esperar

pyautogui.PAUSE = 0.5

def login():
    pyautogui.press("win")
    pyautogui.write("Chrome")
    pyautogui.press("enter")
    pyautogui.write("https://dlp.hashtagtreinamentos.com/python/intensivao/login")
    pyautogui.press("enter")
    esperar(3)

    pyautogui.click(x=339, y=412)
    pyautogui.write("email-corporativo@gmail.com")
    pyautogui.press("tab")
    pyautogui.write("Senhadificil")
    pyautogui.press("tab")
    pyautogui.press("enter")
    esperar(2)


def cadastrar_produtos(tabela: pd.DataFrame):
    for linha in tabela.index:
        codigo = str(tabela.loc[linha, "codigo"])
        marca = str(tabela.loc[linha, "marca"])
        tipo = str(tabela.loc[linha, "tipo"])
        categoria = str(tabela.loc[linha, "categoria"])
        preco_unitario = str(tabela.loc[linha, "preco_unitario"])
        custo = str(tabela.loc[linha, "custo"])
        obs = tabela.loc[linha, "obs"]

        pyautogui.click(x=307, y=308)
        pyautogui.write(codigo)
        pyautogui.press("tab")

        pyautogui.write(marca)
        pyautogui.press("tab")

        pyautogui.write(tipo)
        pyautogui.press("tab")

        pyautogui.write(categoria)
        pyautogui.press("tab")

        pyautogui.write(preco_unitario)
        pyautogui.press("tab")

        pyautogui.write(custo)
        pyautogui.press("tab")

        if pd.notna(obs):
            pyautogui.write(str(obs))

        pyautogui.press("tab")
        pyautogui.press("enter")
        esperar(1)
