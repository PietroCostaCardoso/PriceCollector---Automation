# Esta camada contém o modelo de dados e as regras de negócio.

from dataclasses import dataclass


@dataclass(frozen=True)
class Produto:
    titulo: str
    preco: float
    link: str
    avaliacao: float | None = None
    quantidade_avaliacoes: int | None = None
    condicao: str | None = None
    frete_gratis: bool = False


def Calculate(produto: Produto) -> float:
    """Calcula uma pontuação proporcional à avaliação"""
    if produto.preco <= 0:
        return 0.0

    if produto.avaliacao is not None:
        nota = min(max(produto.avaliacao, 0.0), 5.0)
        volume = min(produto.quantidade_avaliacoes or 0, 1000) / 1000
        confiabilidade = 0.85 + (0.15 * volume)
    else:
        nota = 3.5
        confiabilidade = 0.85

    return round((nota * confiabilidade * 100) / produto.preco, 6)


def Organize(
    produtos: list[Produto],
    preco_maximo: float | None = None,
    ordenar_por: str = "custo e beneficio",
) -> list[Produto]:
    """Filtra o preço e a ordena"""
    filtrados = [
        produto
        for produto in produtos
        if preco_maximo is None or produto.preco <= preco_maximo
    ]

    if ordenar_por == "menor preco":
        return sorted(filtrados, key=lambda produto: produto.preco)

    if ordenar_por == "melhor avaliacao":
        return sorted(
            filtrados,
            key=lambda produto: (
                produto.avaliacao if produto.avaliacao is not None else -1,
                produto.quantidade_avaliacoes or 0,
            ),
            reverse=True,
        )

    if ordenar_por == "frete gratis":
        return sorted(
            filtrados,
            key=lambda produto: (not produto.frete_gratis, produto.preco),
        )

    if ordenar_por == "":
        return sorted(
            filtrados,
            key=lambda produto: (produto.frete_gratis, Calculate(produto)),
            reverse=True,
        )

    return sorted(
        filtrados,
        key=Calculate,
        reverse=True,
    )


def benefit(produtos: list[Produto]) -> Produto | None:
    """Retorna o produto que mais vale a pena"""
    ordenados = Organize(produtos, ordenar_por="custo e beneficio")
    return ordenados[0] if ordenados else None