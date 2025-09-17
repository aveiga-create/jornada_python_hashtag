from automacao import login, cadastrar_produtos
import pandas as pd


caminho_csv = "C:\\Users\\KABUM\\Documents\\estudos\\jornada_python_hashtag\\automacao_login\\dados\\produtos.csv"

def main():

    login()

    tabela = pd.read_csv(caminho_csv)

    cadastrar_produtos(tabela)

if __name__ == "__main__":
    main()
