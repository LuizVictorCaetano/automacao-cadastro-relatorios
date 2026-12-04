from src.api import pessoas_filtradas
from playwright.sync_api import sync_playwright

resultados = []

def executar_automacao():
    with sync_playwright() as p:
    
        navegador = p.chromium.launch(headless=False)
        pagina = navegador.new_page()
        pagina.goto("https://demoqa.com/text-box")

        for pessoa in pessoas_filtradas:
            nome = pessoa["nome"]
            email = pessoa["email"]
            endereco = pessoa["endereco"]
            endereco_texto = (
                f'{endereco["city"]}, '
                f'{endereco["street"]}, '
                f'{endereco["suite"]}'
            )

            pagina.get_by_placeholder("Full Name").fill(nome)
            pagina.get_by_placeholder("name@example.com").fill(email)
            pagina.get_by_placeholder("Current Address").fill(endereco_texto)
            pagina.locator("textarea#permanentAddress").fill(endereco_texto)

            pagina.locator("#submit").click()

            pagina.locator("#output").wait_for(state="visible")

            resultado = pagina.locator("#output").inner_text()
            print(resultado)

            resultados.append({
                "nome":nome,
                "email":email,
                "endereco":endereco_texto,
                "status":"Sucesso",
            }
            )

        input("E N T E R")
        navegador.close()
