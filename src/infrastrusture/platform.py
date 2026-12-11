# Coleta os dados exibidos

import re
from urllib.parse import quote_plus

from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from src.domain.Prod import Produto

# Converte o preço
def transform(preco: str) -> float | None:
    if not preco:
        return None

    cleaned = re.sub(r"[^0-9,]", "", preco)
    if not cleaned:
        return None

    if "," in cleaned:
        reais, centavos = cleaned.rsplit(",", 1)
        cleaned = reais.replace(",", "") + "." + centavos[:2]

    try:
        valor = float(cleaned)
        return valor if valor > 0 else None
    except ValueError:
        return None

# buca a avaliação
def search(card) -> tuple[float | None, int | None]:
    avaliacao: float | None = None
    quantidade_avaliacoes: int | None = None

    for elemento in card.find_elements(By.CSS_SELECTOR, "span, p"):
        texto = elemento.text.strip()

        # Procura uma nota entre 1 e 5
        for palavra in texto.split():
            palavra = palavra.replace("(", "").replace(")", "")
            palavra = palavra.replace(",", ".")

            try:
                nota = float(palavra)
                if 1 <= nota <= 5:
                    avaliacao = nota
                    break
            except ValueError:
                continue

        # Procura a quantidade de avaliações
        minusculo = texto.lower()
        if "avalia" in minusculo or "opini" in minusculo:
            QtdTexto = "quantidade "

            for caractere in texto:
                if caractere.isdigit():
                    QtdTexto += caractere

            if QtdTexto:
                quantidade_avaliacoes = int(QtdTexto)

    return avaliacao, quantidade_avaliacoes


def TextoCard(card) -> str:
    return " ".join(card.text.lower().split())

# Busca produtos no Mercado Livre
def searchProdutos(
    driver: WebDriver,
    termo: str,
    timeout: int = 15,
    paginas: int = 1,
) -> list[Produto]:
    produtos: list[Produto] = []
    links_vistos: set[str] = set()

    for pagina in range(max(1, paginas)):
        termo_codificado = quote_plus(termo.strip())
        if pagina == 0:
            url = f"https://lista.mercadolivre.com.br/{termo_codificado}"
        else:
            deslocamento = 50 * pagina
            url = f"https://lista.mercadolivre.com.br/{termo_codificado}_Desde_{deslocamento + 1}"

        driver.get(url)
        wait = WebDriverWait(driver, timeout)

        try:
            cards = wait.until(
                EC.presence_of_all_elements_located(
                    (
                        By.CSS_SELECTOR,
                        "li.ui-search-layout__item, div.ui-search-result__content, div.andes-card",
                    )
                )
            )
        except TimeoutException:
            raise TimeoutError(
                "O Mercado Livre demorou demais, tente novamente "
            ) from None

        if "captcha" in driver.current_url.lower() or "captcha" in driver.page_source.lower():
            raise RuntimeError(
                "O Mercado Livre apresentou uma proteção anti-bot "
            )

        for card in cards:
            try:
                link_elementos = card.find_elements(By.CSS_SELECTOR, "a[href]")
                link = next(
                    (
                        elemento.get_attribute("href")
                        for elemento in link_elementos
                        if elemento.get_attribute("href")
                        and "/mercadolivre.com.br/" in elemento.get_attribute("href")
                    ),
                    None,
                )

                if not link:
                    link = next(
                        (
                            elemento.get_attribute("href")
                            for elemento in link_elementos
                            if elemento.get_attribute("href")
                        ),
                        None,
                    )

                titulo_elemento = next(
                    (
                        elemento
                        for elemento in card.find_elements(By.CSS_SELECTOR, "h2, a.poly-component__title, .ui-search-item__title")
                        if elemento.text.strip()
                    ),
                    None,
                )

                preco_elemento = next(
                    (
                        elemento
                        for elemento in card.find_elements(
                            By.CSS_SELECTOR,
                            ".andes-money-amount__fraction, .price-tag-fraction",
                        )
                        if elemento.text.strip()
                    ),
                    None,
                )

                if not link or not titulo_elemento or not preco_elemento:
                    continue

                titulo = titulo_elemento.text.strip()
                preco = transform(preco_elemento.text)
                if not titulo or preco is None or link in links_vistos:
                    continue

                avaliacao, quantidade_avaliacoes = search(card)
                texto_card = TextoCard(card)

                if "novo" in texto_card:
                    condicao = "Novo"
                elif "usado" in texto_card:
                    condicao = "Usado"
                else:
                    condicao = None

                produto = Produto(
                    titulo=titulo,
                    preco=preco,
                    link=link,
                    avaliacao=avaliacao,
                    quantidade_avaliacoes=quantidade_avaliacoes,
                    condicao=condicao,
                    frete_gratis="frete grátis" in texto_card
                    or "envio grátis" in texto_card,
                )
                produtos.append(produto)
                links_vistos.add(link)
            except Exception:
                # Um card inválido não deve interromper toda a coleta.
                continue

    return produtos