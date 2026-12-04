
# Automação de Cadastro de Usuários e Geração de Relatórios

Projeto de automação desenvolvido em Python que consulta dados de usuários por meio de uma API, filtra registros com base em uma condição, realiza cadastros automaticamente em uma página web e gera um relatório em Excel.

## Funcionalidades

- Consulta de usuários utilizando a biblioteca Requests.
- Tratamento de erros durante as requisições HTTP.
- Filtragem de usuários cujo e-mail termina em `.biz`.
- Preenchimento automático de formulários utilizando Playwright.
- Validação dos cadastros realizados.
- Organização dos resultados com Pandas.
- Geração de relatório em Excel.

## Tecnologias utilizadas

- Python
- Requests
- Playwright
- Pandas
- OpenPyXL
- JSON
- API REST

## Estrutura do projeto

```text
automacao-cadastro-relatorios/
│
├── main.py
│
├── src/
│   ├── api.py
│   ├── automacao.py
│   └── relatorio.py
│
├── output/
│   └── relatorio.xlsx
│
├── README.md
├── requirements.txt
└── .gitignore
```

## Como executar o projeto

**1. Clone o repositório**

```bash
git (https://github.com/LuizVictorCaetano/automacao-cadastro-relatorios)
```

**2. Entre na pasta do projeto**

```bash
cd automacao-cadastro-relatorios
```

**3. Instale as dependências**

```bash
pip install -r requirements.txt
```

**4. Instale os navegadores do Playwright**

```bash
playwright install
```

**5. Execute o projeto**

```bash
python main.py
```

## Resultado

Ao finalizar a execução, o projeto gera um arquivo Excel dentro da pasta `output`, contendo:

- Nome do usuário.
- E-mail.
- Endereço.
- Status do cadastro.

## Objetivo

Este projeto foi desenvolvido com o objetivo de praticar e consolidar conhecimentos em Python, integração com APIs, automação web, manipulação de dados e geração de relatórios.

Também busca demonstrar a aplicação dessas tecnologias em um fluxo de automação que simula uma atividade administrativa.

---

**Desenvolvido com Python.**
