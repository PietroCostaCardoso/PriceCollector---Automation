from selenium import webdriver
from selenium.webdriver.chrome.options import Options


def criarDrive(headless: bool = False) -> webdriver.Chrome:
    opcoes = Options()

    opcoes.add_argument("--no-sandbox")
    opcoes.add_argument("--disable-dev-shm-usage")
    opcoes.add_argument("--disable-gpu")
    opcoes.add_argument("--disable-software-rasterizer")
    opcoes.add_argument("--no-first-run")
    opcoes.add_argument("--no-default-browser-check")
    opcoes.add_argument("--remote-allow-origins=*")
    opcoes.add_argument("--window-size=1366,768")
    opcoes.add_argument("--disable-blink-features=AutomationControlled")

    if headless:
        opcoes.add_argument("--headless=new")

    ultimo: Exception | None = None
    for tentativa in range(1, 3):
        try:
            return webdriver.Chrome(options=opcoes)
        except Exception as erro:
            ultimo = erro
            if tentativa == 1:
                print("[AVISO] O Chrome não iniciou na primeira tentativa. Tentando novamente...")

    raise RuntimeError(
        "Não foi possível iniciar o navegador Chrome. "
    ) from ultimo