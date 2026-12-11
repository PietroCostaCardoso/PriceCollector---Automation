# o CLI vai usar o argparse para pegar os argumentos do terminal, e se não tiver, vai pedir pro usuário digitar o produto que quer buscar.

import argparse


ORDENS_DISPONIVEIS = {
    "custo-beneficio": "custo e beneficio",
    "menor-preco": "menor preco",
    "melhor-avaliacao": "melhor avaliacao",
}


def validate(valor: str) -> float:
    try:
        preco = float(valor.replace(".", "").replace(",", "."))
    except ValueError as erro:
        raise argparse.ArgumentTypeError("Use um número válido") from erro
    if preco <= 0:
        raise argparse.ArgumentTypeError("O preço máximo deve ser maior que zero.")
    return preco


def GetTerm() -> tuple[str, float | None, bool, str, int]:
    parser = argparse.ArgumentParser(
        prog="PriceCollector",
        description="Encontre produtos no Mercado Livre e compare preços pelo terminal.",
    )
    parser.add_argument("produto", nargs="?", help="Nome do produto para pesquisar")
    parser.add_argument(
        "--max-preco",
        type=validate,
        default=None,
        metavar="VALOR",
        help="Preço máximo em reais",
    )
    parser.add_argument(
        "--headless",
        action="store_true",
        help="Executa o navegador sem abrir uma janela",
    )
    parser.add_argument(
        "--ordem",
        choices=ORDENS_DISPONIVEIS,
        default="custo-beneficio",
        help="Critério usado para ordenar os resultados",
    )
    parser.add_argument(
        "--paginas",
        type=int,
        choices=range(1, 6),
        default=1,
        metavar="1-5",
        help="Quantidade de páginas do Mercado Livre a consultar",
    )
    args = parser.parse_args()

    termo = args.produto.strip() if args.produto else ""
    if not termo:
        termo = input("Qual produto você deseja encontrar aqui no PriceCollector? ").strip()

    return (
        termo,
        args.max_preco,
        args.headless,
        ORDENS_DISPONIVEIS[args.ordem],
        args.paginas,
    )


def reconsult() -> str:
    while True:
        termo = input("Digite o nome do próximo produto: ").strip()
        if termo:
            return termo
        print("Você precisa informar um nome de produto.")


def recollect() -> bool:
    resposta = input("Deseja realizar outra busca? [s/N]: ").strip().lower()
    return resposta in {"s", "sim", "y", "yes"}


def reprompt() -> str:
    return reconsult()