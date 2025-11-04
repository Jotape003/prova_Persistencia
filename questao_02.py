import pandas as pd

dados = pd.Series([12000, 17500, 14300, 16000, 19500],
                  index = ["Lucas Brasi","Peter Clemenza","Sal Tessio","Tom Hagen", "Michael Corleone"])

try:
    print("Valor total arrecado: ", dados.sum())
    print("Média das receitas: ", dados.mean())
    print("Associado que mais arrecadou: ", dados.idxmax())
except KeyError as e:
    print("Ocorreu uma exceção: ", type(e).__name__)