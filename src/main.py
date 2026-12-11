from src.domain.Prod import Organize
from src.infrastrusture.browser import criarDrive
from src.infrastrusture.platform import searchProdutos
from src.presentation.cli import (
    recollect,
    reprompt,
    GetTerm,
)
from src.presentation.view import exibir_erro, exibir_resultados, exibir_status

# Fecha o navegador depois que todas as informações forem extraídas
def closeNav(driver) -> None:
    if driver is not None:
        driver.quit()


def main() -> None:
    termo, preco_maximo, headless, ordenar_por, paginas = GetTerm()
    if not termo:
        exibir_erro("Você precisa informar o nome de um produto")
        return

    while True:
        exibir_status("Preparando o navegador para iniciar a busca...")

        try:
            driver = criarDrive(headless=headless)
        except RuntimeError as erro:
            exibir_erro(str(erro))
            return

        exibir_status(f"Consultando o Mercado Livre por \"{termo}\"...")

        try:
            produtos_brutos = searchProdutos(
                driver,
                termo,
                paginas=paginas,
            )
        except TimeoutError as erro:
            closeNav(driver)
            exibir_erro(str(erro))
        except RuntimeError as erro:
            closeNav(driver)
            exibir_erro(str(erro))
        except Exception as erro:
            closeNav(driver)
            exibir_erro(f"Ocorreu uma falha inesperada durante a coleta: {erro}")
        else:
            closeNav(driver)
            exibir_status("Informações extraídas. Página do Mercado Livre fechada", "green")

            exibir_status(
                f"{len(produtos_brutos)} produto(s) encontrados. Aplicando filtros...",
                "yellow",
            )
            ordenados = Organize(
                produtos_brutos,
                preco_maximo=preco_maximo,
                ordenar_por=ordenar_por,
            )

            melhor = ordenados[0] if ordenados else None
            exibir_resultados(ordenados, melhor, termo=termo)

            if not ordenados:
                exibir_status(
                    "Sugestão: tente aumentar o preço máximo ou usar um termo mais geral.",
                    "yellow",
                )

        if not recollect():
            exibir_status("Busca finalizada. Obrigado por usar o PriceCollector!", "green")
            break

        termo = reprompt()


if __name__ == "__main__":
    main()