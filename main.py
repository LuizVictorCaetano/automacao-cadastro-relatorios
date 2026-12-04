from src.api import buscar_pessoas
from src.automacao import executar_automacao
from src.relatorio import gerar_relatorio

def main():
    pessoas = buscar_pessoas()

    resultados = executar_automacao()

    gerar_relatorio()

if __name__ == "__main__":
    main()
