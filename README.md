# 🎬 CineRecife — Sistema de Gestão de Cinema

Projeto final da disciplina Laboratório de Programação 2026.2 — Profª Rafaella Matos

## Grupo 7

| Integrante | Matrícula | Usuário GitHub | Funções sob sua responsabilidade |
| Gisely Rocha Souto | 71773867423 | giselysouto-dev | exibir_menu, listar_filmes, cadastrar_filme |
| Letícia Rocha de Sena | 258506 | leticiarocha-dev | remover_filmes, buscar_filmes |
| Julia Beatriz | 259629 | beatrizjulia550-ctrl | vender_ingressos, cancelar_venda |
| Juan Felipe | 260260 | juanfelipe4-dev | relatorio_bilheteria, bomboniere |

- Líder: Gisely Rocha
- Variante (pela matrícula do(a) líder): 2-3 — R$ 32,00, terça-feira, 25%, 50 assentos, Documentário.

## Sobre o sistema
Nosso código é um sistema de bilheteria de um cinema. Ele possui um menu - para listar e cadastrar filmes, removê-los ou buscá-los por gênero. Ele também realiza a venda de ingressos, levando em conta a idade, meia-entrada e desconto promocional. Também realiza o cancelamento de vendas, estornando o valor e liberando o assento. No relatório, estão disponibilizados o total que foi arrecadado com a venda dos ingressos, a quantidade de ingressos por filme, qual foi o filme mais vendido e a ocupação das sessões, além de oferecer a simulação com o reajuste.

## Como executar
1. Tenha o Python 3 instalado (ou use o Codespaces / Colab).
2. Baixe o arquivo `cinerecife.py`.
3. No terminal, rode: `python cinerecife.py`

## Funcionalidades
- [X] Listar filmes
- [X] Cadastrar filme
- [X] Remover filme
- [X] Buscar por gênero
- [X] Vender ingresso
- [X] Cancelar venda
- [X] Relatório
(Marque com [x] o que funciona. Se algo ficou incompleto, explique aqui.)

## Estruturas de dados utilizadas
(Explique por que usou lista, tupla, set e dictionary em cada parte do sistema.)

## Como funciona cada parte
Cada integrante escreve, com as próprias palavras, como funcionam as funções pelas quais foi responsável e uma decisão que tomou (por exemplo, por que usou um set ali). Mínimo de 1 parágrafo por integrante.

### Nome do integrante — funções: exemplo_1(), exemplo_2()
Gisely Rocha - funções: exibir_menu(), listar_filme(filmes), cadastrar_filme(filmes)
Letícia Rocha - funções: remover_filmes(), buscar_filmes()
Julia Beatriz - funções: vender_ingressos(), cancelar_venda()
Juan Felipe - funções: relatorio_bilheteria(), bomboniere()

## Exemplo de uso
========== CINERECIFE ==========
1 - Listar filmes em cartaz
2 - Cadastrar filmes
3 - Remover filme
4 - Buscar filme por gênero
5 - Comprar ingresso
6 - Cancelar ingresso
7 - Bomboniere
8 - Relatório do cinema
0 - Sair
Escolha uma opção: ------------------------------
Código: 104
Título Frevo no Pé
Gênero Comédia
Classificação 0
Duração 1h28min
Sessão 13:00
Assentos disponíveis 50
Sessão 16:00
Assentos disponíveis 50
------------------------------
Código: 101
Título Maré Alta no Capibaribe
Gênero Drama
Classificação 12
Duração 1h50min
Sessão 14:00
Assentos disponíveis 50
Sessão 19:00
Assentos disponíveis 50
------------------------------
Código: 103
Título O Segredo do Casarão
Gênero Terror
Classificação 16
Duração 1h42min
Sessão 21:00
Assentos disponíveis 50
------------------------------
Código: 102
Título Robôs do Sertão
Gênero Ficção científica
Classificação 10
Duração 1h35min
Sessão 15:30
Assentos disponíveis 50
Sessão 18:00
Assentos disponíveis 50
Sessão 20:30
Assentos disponíveis 50
------------------------------
Código: 105
Título Stray Kids: The DominATE Experience
Gênero Documentario
Classificação 12
Duração 2h24min
Sessão 16:00
Assentos disponíveis 50
Sessão 19:00
Assentos disponíveis 50

========== CINERECIFE ==========
1 - Listar filmes em cartaz
2 - Cadastrar filmes
3 - Remover filme
4 - Buscar filme por gênero
5 - Comprar ingresso
6 - Cancelar ingresso
7 - Bomboniere
8 - Relatório do cinema
0 - Sair
Escolha uma opção: 

## Maior dificuldade e como resolvi
- Gisely e Letícia: A nossa maior dificuldade foi na função de .lower(), que serve para converter todas as letras maiúsculas de um string em um letras minuúsculas e retorna uma nova string sem alterar a string original. Além disso, uma outra dificuldade foi a indentação adequada na hora da montagem do código, mas quando revisamos nossa parte, conseguimos corrigir os erros. Assim como na função .lower(), precisamos consultar anotações para poder adicioná-la corretamente.

## Declaração de uso de Inteligência Artificial
Marque UMA opção:

- [X] Declaro que NÃO utilizei nenhuma ferramenta de IA neste projeto.
- [ ] Declaro que utilizei IA apenas para os fins permitidos, conforme abaixo:

| Integrante | Ferramenta | Data | Pergunta feita (copie exatamente) | O que fez com a resposta |
|------------|------------|------|-----------------------------------|--------------------------|
|            |            |      |                                   |                          |

Declaramos que todo o código deste repositório foi escrito pelos integrantes do grupo.
