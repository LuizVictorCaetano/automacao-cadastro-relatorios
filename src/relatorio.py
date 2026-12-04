from src.automacao import resultados
import pandas as pd

def gerar_relatorio():
    df = pd.DataFrame(resultados)
    df.to_excel("output/cadastros.xlsx",index=False)
