# Essa parte é aonde vai a apresentação dos resultados no terminal

from rich.console import Console
from rich.panel import Panel
from rich.table import Table

from src.domain.Prod import Produto

console = Console()


def exibir_status(mensagem: str, estilo: str = "cyan") -> None:
    console.print(f"[{estilo}]●[/{estilo}] {mensagem}")


def exibir_erro(mensagem: str) -> None:
    console.print(Panel(mensagem, title="Não foi possível concluir", border_style="red"))


def exibir_resultados(
    produtos: list[Produto],
    melhor: Produto | None,
    termo: str | None = None,
) -> None:
    if not produtos:
        console.print(
            Panel(
                "Nenhum produto atende aos critérios informados. ",
                title="Nenhum resultado encontrado",
                border_style="yellow",
            )
        )
        return

    if melhor:
        avaliacao = (
            f"{melhor.avaliacao:.1f}/5"
            if melhor.avaliacao is not None
            else "Não informada"
        )
        quantidade = (
            f" · {melhor.quantidade_avaliacoes:,} avaliações".replace(",", ".")
            if melhor.quantidade_avaliacoes
            else ""
        )
        frete = " · Frete grátis" if melhor.frete_gratis else ""

        console.print(
            Panel(
                f"[bold white]{melhor.titulo}[/bold white]\n"
                f"[bold green]Preço: R$ {melhor.preco:,.2f}[/bold green]\n"
                f"[bold]Avaliação:[/bold] {avaliacao}{quantidade}\n"
                f"[bold]Link:[/bold] [link={melhor.link}]Abrir produto[/link]{frete}",
                title="Melhor opção encontrada" if not termo else f" Melhor opção — {termo}",
                border_style="green",
            )
        )

    tabela = Table(
        title=f"Produtos encontrados · {len(produtos)} resultado(s)",
        show_lines=False,
    )
    tabela.add_column("#", justify="right", style="cyan", no_wrap=True)
    tabela.add_column("Produto", style="white", max_width=48)
    tabela.add_column("Preço", justify="right", style="green", no_wrap=True)
    tabela.add_column("Avaliação", justify="right", no_wrap=True)
    tabela.add_column("Condição", justify="center", no_wrap=True)
    tabela.add_column("Destaques", justify="left")
    tabela.add_column("Link", justify="center", no_wrap=True)

    menor_preco = min(produto.preco for produto in produtos)

    for indice, produto in enumerate(produtos[:15], start=1):
        nota = (
            f"{produto.avaliacao:.1f}"
            if produto.avaliacao is not None
            else "—"
        )
        destaques: list[str] = []
        if produto.preco == menor_preco:
            destaques.append("MENOR PREÇO")
        if produto.frete_gratis:
            destaques.append("FRETE GRÁTIS")
        if produto is melhor:
            destaques.append("MELHOR ESCOLHA")

        tabela.add_row(
            str(indice),
            produto.titulo,
            f"R$ {produto.preco:,.2f}",
            nota,
            produto.condicao or "Não informado",
            " · ".join(destaques) if destaques else "—",
            f"[link={produto.link}]Abrir[/link]",
        )

    console.print(tabela)
    console.print(
        "[dim]Clique em “Abrir” para acessar o produto[/dim]"
    )