# Como Construir uma Automação (PriceCollector)

Este documento registra os conceitos principais sobre como estruturar uma automação web em Python, o papel de cada diretório na arquitetura do projeto e as dúvidas esclarecidas antes da implementação do código.

---

## Como uma Automação de Coleta de Preços Funciona

A ideia central é fazer o programa agir como um robô que reproduz no navegador o que seria feito manualmente, mas de forma repetível e rápida:

1. **Entrada pelo terminal:** você informa o termo de busca desejado e, se quiser, um valor máximo de referência.
2. **Abertura do navegador:** o Selenium inicia o navegador (visível durante testes e desenvolvimento, ou em modo *headless*, sem janela aberta, em produção).
3. **Acesso e espera:** o robô abre a página de busca do e-commerce e aguarda os elementos carregarem, já que páginas dinâmicas dependem de JavaScript para exibir informações na tela.
4. **Extração dos dados:** o robô localiza cada produto listado e coleta informações essenciais como título, preço e link, convertendo o preço textual em valor numérico para permitir comparações.
5. **Regras de negócio:** os itens coletados passam por um filtro de preço limite (quando informado) e são ordenados do menor para o maior preço.
6. **Exibição e encerramento:** o resultado aparece organizado no terminal (com formatação visual via `Rich`) e o navegador é fechado ao final para liberar recursos.

---

## O que Vai em Cada Diretório da Arquitetura em Camadas

Separar o projeto em camadas mantém o código organizado, testável e fácil de manter, evitando que responsabilidades diferentes fiquem misturadas em um único arquivo:

* **`src/domain/` (`prod.py`):** contém o modelo do produto e as regras de negócio (filtrar por valor limite e ordenar do menor para o maior preço). Não depende de navegador, site ou interface do terminal.
* **`src/infrastructure/` (`browser.py` e `mercado_livre.py`):** cuida da comunicação com o mundo externo. `browser.py` configura e encerra o navegador com Selenium; `platform.py` acessa a busca, aguarda o carregamento e extrai os dados dos produtos.
* **`src/presentation/` (`cli.py` e `view.py`):** cuida da interação com quem usa o programa no terminal. `cli.py` lê os argumentos e flags passados na linha de comando; `view.py` formata a saída em tabela com cores e mensagens claras.
* **`main.py`:** funciona como o ponto de entrada que conecta as camadas na ordem certa (lê argumentos, busca os dados, aplica filtros/ordenação e exibe o resultado).
* **Arquivos de apoio (`requirements.txt`, `.gitignore`, `README.md`):** registram dependências, ignoram pastas temporárias ou de ambiente virtual no Git e documentam o projeto.

---

## Dúvidas Esclarecidas

### 1. Precisa usar a API oficial do Mercado Livre?
**Não é necessário.** Como o foco do projeto é aprender automação via navegador com Selenium, o robô lê diretamente a página carregada no navegador. A API oficial é outra abordagem (via requisições estruturadas com autenticação/credenciais), que tem vantagens de estabilidade, mas não é exigida para praticar automação web com Selenium.

### 2. Por onde geralmente se começa ao construir uma automação?
Costuma-se começar **pelo ambiente e pelas regras mais independentes** (como o domínio e a modelagem dos dados), e só depois avançar para a abertura do navegador, extração na página real, interface do terminal e orquestração final. Começar assim reduz falhas logo no início, facilita testes rápidos e deixa claro qual formato de dado o restante do sistema espera receber.