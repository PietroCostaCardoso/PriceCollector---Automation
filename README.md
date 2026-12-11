# PriceCollector - Automation
É uma ferramenta de automação via linha de comando (CLI) desenvolvida em Python. O objetivo do projeto é realizar buscas automatizadas de produtos em e-commerces, extrair preços atualizados em tempo real, aplicar filtros de valor limite e exibir os resultados organizados do menor para o maior preço diretamente no terminal.

A aplicação foi desenvolvida seguindo os princípios da **Layered Architecture (Arquitetura em Camadas)**, garantindo desacoplamento entre a interface do terminal, as regras do negócio e o motor de automação web.

---

## Arquitetura

O código foi organizado no padrão de **Arquitetura em Camadas**, dividindo responsabilidades para manter o código limpo, testável e de fácil manutenção:

```text
PriceCollector-Automation/
│ src                   
│   ├── domain             
│   │   └── prod.py      # Modelo de dados e filtros de negócio
│   │
│   ├── infrastructure     
│   │   ├── browser.py       # Configuração do Selenium e Driver Headless
│   │   └── mercado_livre.py # Scraper especializado em extrair dados do site
│   │
│   └── presentation      
│       ├── cli.py          # Leitura de argumentos/flags do terminal (argparse)
│       └── view.py         # Formatação de tabelas e cores no terminal (Rich)
│
├── .gitignore              # Arquivos ignorados pelo Git 
├── main.py                 # Ponto de entrada (conecta todas as camadas)
├── README.md               # Documentação do projeto
├── requirements.txt        # Dependências do Python 
│
```  
---
## Sobre a Automação com Selenium

Para a raspagem e extração dinâmica de dados, o projeto utiliza o **Selenium WebDriver**. 

### Por que o Selenium foi escolhido?
Muitos e-commerces modernos carregam suas informações e preços de forma assíncrona utilizando JavaScript. Diferente de bibliotecas simples de requisições HTTP (como `requests`), o Selenium executa um navegador completo em segundo plano (*Headless Chrome*).

### Principais recursos applied:
* **Modo Headless:** O navegador roda de forma invisível, sem abrir janelas na tela do usuário, garantindo rapidez e eficiência.
* **Wait Explícito :** O robô aguarda dinamicamente os elementos carregarem na página antes de tentar capturar os dados, evitando erros de sincronismo.
* **Captura Inteligente:** Localização precisa de títulos, links, frações de valores e centavos dos produtos.

---

### ScreenShots
 <div align="center">
  <img src="https://github.com/user-attachments/assets/0d71dac9-7bb2-4c6e-bd82-2334af9d55f7" width="45%" />
  <img src="https://github.com/user-attachments/assets/7278f5bb-8f27-48b7-a088-a0f077aead7b" width="45%" />
</div>

## Como Inicializar ?
```text
1. Clonar o repositório
git clone 

cd PriceCollector-Automation

2. Criar o ambiente virtual (.venv)
python3 -m venv .venv

3. Ativar o ambiente virtual

# No Linux / macOS:
source venv/bin/activate

# No Windows (PowerShell):
 .\venv\Scripts\Activate.ps1

4. Instalar as dependências 
pip install -r requirements.txt

# 5. Executar a automação


```
