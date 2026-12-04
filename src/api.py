import requests
from requests.exceptions import HTTPError, Timeout, RequestException

pessoas_filtradas = []

def buscar_pessoas():
    try:
        respostas = requests.get(
            "https://jsonplaceholder.typicode.com/users",
            timeout=10,
            params={
                "page":1,
                "limit":10
            }
    )

        respostas.raise_for_status()

        pessoas = respostas.json()

        for pessoa in pessoas:
            nome = pessoa["name"]
            email = pessoa["email"]
            endereco = pessoa["address"]

            if email.endswith(".biz"):
              pessoas_filtradas.append({
                 "nome":nome,
                 "email":email,
                    "endereco":endereco,
                })

    except HTTPError as erro:
        print("Erro de http:",erro)
    except Timeout as erro:
        print("tempo esgotado!",erro)
    except RequestException as erro:
        print("erro inesperado:",erro)
