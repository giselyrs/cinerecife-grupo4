# 🎬 CineRecife — Sistema de Gestão de Cinema

Projeto final da disciplina Laboratório de Programação 2026.2 — Profª Rafaella Matos

## Grupo 7

| Integrante | Matrícula | Usuário GitHub | Funções sob sua responsabilidade |
| Gisely Rocha Souto | 258459 | giselysouto-dev | exibir_menu, listar_filmes, cadastrar_filme |
| Letícia Rocha de Sena | 258506 | leticiarocha-dev | remover_filmes, buscar_filmes |
| Julia Beatriz | 259629 | beatrizjulia550-ctrl | vender_ingressos, cancelar_venda |
| Juan Felipe | 260260 | juanfelipe4-dev | relatorio_bilheteria, bomboniere |

- Líder: Gisely Rocha
- Variante (pela matrícula do(a) líder): 8-9 — R$ 26,00, sexta-feira, 35%, 36 assentos, Ficção Científica.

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
- [X] Bomboniere
(Marque com [x] o que funciona. Se algo ficou incompleto, explique aqui.)

## Estruturas de dados utilizadas
- Gisely e Letícia: Utilizamos as listas para armazenar os filmes cadastrados. Nessa variável filmes da lista, adicionamos novos registros com append() ou remover com remove(). Utilizamos as tuplas para armazenar os horários das sessões dos filmes, justamente para não permitir uma alteração direta nos horários. Usamos dictionary para armazenar as informações de cada filme, como código, filme, gênero, classificação indicativa; escolhemos essa estrutura porque cada informação possui uma chave que facilita a identificação e o acesso, além de que ela relaciona os horários aos assentos ocupados.
- Julia Beatriz: Lista (list): Utilizei listas para armazenar os filmes e as vendas realizadas, facilitando a inclusão, remoção e consulta das informações. Tupla (tuple): Utilizei tuplas para guardar os horários das sessões dos filmes, deixando essas informações organizadas para a escolha durante a compra. Set (conjunto): Utilizei o set para controlar os assentos ocupados em cada sessão, evitando que o mesmo lugar fosse vendido mais de uma vez. Dicionário (dictionary): Utilizei dicionários para organizar as informações dos filmes e das vendas. Cada dado fica identificado por uma chave, como código, título, sessão, assento e valor.
- Juan Felipe: a função gerar_relatorio: imprime o fechamento do dia do cinema, recebe a lista de filmes, as vendas de ingressos e as vendas da bomboniere. O relatorio tem 6 partes, a primeira soma o valor de todos os ingressos e conta quantas foram meia e quantas foram inteiras, a segunda conta quantos ingressos cada filme vendeu e imprime em ordem alfabetica, depois descobre o maior numero de vendas e mostra o filme mais vendido, a terceira calcula a porcentagem de assentos ocupados em relação a capacidade, a quarta lista cada genero de uma unica vez utilizando set, a quinta simula um reajuste, calcula quanto cada venda seria com 10% a mais e mostra o total reajustado e por ultimo a sexta é da bomboniere que soma o total vendido da bomboniere e verifica qual foi o produto mais vendido e depois mostra o total geral do cinema (ingressos + bomboniere). Lista de dicionários: filmes, vendas e bomboniere são listas e cada elemento é um dicionário(venda["valor"], filme["titulo"], etc). list comprehensions: cria listas temporárias para somar valores e contar inteiras com len() e também geram filmeMI e produtoMV, listas com os mais vendidos que podem ter mais de um item em caso de empate. dicionário contagem: relaciona titulo do filme e quantidade de ingressos onde o .get(titulo, 0) + 1 evita o erro quando o titulo ainda não existe. dicionário quantidades: mesma ideia do contagem, relaciona o nome do produto e quantidade total vendida na bomboniere. dicionário filme["ocupados"]: relaciona cada sessão aos assentos ocupados, o len() conta quantos são. set gêneros: guarda cada gênero uma única vez, mesmo se houver vários filmes com o mesmo. lista reajustes: usando o map e lambda para a criar, faz com que o valor de cada venda tenha um reajuste de 10% na mesma ordem de vendas, por isso da para usar o índice i para combinar as duas listas

## Como funciona cada parte
- Gisely e Letícia: A função listar filmes é responsável por apresentar todas as opções em cartaz no cinema, por isso usamos a função sorted com a expressão lambda, para organizar os filmes em ordem alfabética de acordo com os títulos. Em cadastrar filmes, a função permite que o usuário adicione novos filmes no nosso sistema, informando dados necessários, também fizemos uma validação para conferir se há códigos repetidos, classificação inválida, títulos vazios e duração de filme fora do limite. Interessante destacar que os horários de início seção armazenados numa lista, e depois modificado para uma tupla. Em remover filmes, ela permite a remoção dos filmes cadastrados no cinema pelo código de identificação do filme, fizemos uma verificação para caso o código apontado pelo usuário não seja encontrado, haja uma mensagem informando que o registro não existe. Também fizemos uma função para percorrer a lista de vendas para identificar se existe ingressos vendidos para o filme, pois caso existam ingressos vendidos, o filme não pode ser removido. Caso o código rode normalmente, ele remove utilizando o método remove(). Em buscar filmes por gênero, é possível encontrar o cadastro do filme de acordo com o gênero, para isso usamos a função filter() com a expressão lambda. Nosso sistema percorre os resultados e apresenta o código, título e gênero dos filmes, caso nenhum filme corresponda a pesquisa, o sistema informa que não existe um filme cadastrado naquele gênero. Usamos a buscar_filme(filmes, codigo), que é uma função que recebe como parâmetro a lista de filmes e o código que será pesquisado. Utilizamos o laço de repetição for para percorrer a lista e comparar esse código ao código dos filmes cadastrados, caso haja correspondência, ele retorna o título do filme, se não ele vai retornar None, que indica que o filme não foi localizado.
- Julia Beatriz: A função vender_ingressos() realiza todo o processo de compra. Nela, solicito o código do filme, permito a escolha da sessão e do assento, verifico a idade do cliente conforme a classificação indicativa e calculo o valor do ingresso. Depois, registro a venda e apresento um comprovante com os dados da compra. A função cancelar_venda() permite cancelar uma compra por meio do ID da venda. Nela, localizo o registro, removo a venda e libero o assento ocupado.
- Juan Felipe: A função vender_bomboniere: começa percorrendo o dicionário produtos e mostrando o código, nome, preço e estoque de cada item para que possa mostrar o cardápio da bomboniere, logo em seguida, ele monta o carrinho com um loop, pede que o usuário digite o item desejado e quantidade, a função ela valida se existe o item e se tem estoque (estoque > 0) , logo em seguida se tudo estiver certo, o item é adicionado no carrinho e o subtotal é somado ao total, depois faz a pergunta se quer colocar mais coisas no carrinho, se digitar n ou qualquer outra coisa, o loop é encerrado. Se o carrinho não estiver vazio, o código confere se há pipoca e refri para adicionar o desconto de 10% no total, depois mostra o resumo da compra e pergunta se quer ser finalizada a compra ou não, se for finalizada, o estoque de cada produto adicionado é reduzido e salvo em vendas bomboniere, caso contrario a venda é cancelada e nada muda. dicionário produtos: a chave é o código e o valor é outro dicionário com nome, preço e estoque e permite a busca direto pelo que o usuário digitou (produtos[escola]) e atualiza o estoque depois da venda. tupla(via .items()): cada par vem como uma tupla, que é desempacotada em duas variáveis por meio do for código, produto in. lista carrinho: guarda os itens em ordem na qual foram adicionados, crescendo com .append(), cada elemento é um dicionário com código, produto, quantidade e subtotal. set combo carrinho: guarda os códigos dos produtos sem repetição servindo para checar com o in se tem pipoca e refri, não importa a quantidade. lista vendas bomboniere: histórico das compras finalizadas onde cada elemento é um dicionário com itens e total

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
Escolha uma opção: 1
------------------------------
Código: 104
Título Frevo no Pé
Gênero Comédia
Classificação 0
Duração 1h28min
Sessão 13:00
Assentos disponíveis 36
Sessão 16:00
Assentos disponíveis 36
------------------------------
Código: 101
Título Maré Alta no Capibaribe
Gênero Drama
Classificação 12
Duração 1h50min
Sessão 14:00
Assentos disponíveis 36
Sessão 19:00
Assentos disponíveis 36
------------------------------
Código: 103
Título O Segredo do Casarão
Gênero Terror
Classificação 16
Duração 1h42min
Sessão 21:00
Assentos disponíveis 36
------------------------------
Código: 105
Título Perdidos em Marte
Gênero Ficção Científica
Classificação 12
Duração 2h24min
Sessão 16:00
Assentos disponíveis 36
Sessão 19:00
Assentos disponíveis 36
------------------------------
Código: 102
Título Robôs do Sertão
Gênero Ficção científica
Classificação 10
Duração 1h35min
Sessão 15:30
Assentos disponíveis 36
Sessão 18:00
Assentos disponíveis 36
Sessão 20:30
Assentos disponíveis 36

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
- Julia Beatriz: No começo, tive dificuldade principalmente em utilizar o set para controlar os assentos ocupados, evitando que um mesmo lugar fosse vendido duas vezes. Também precisei garantir que, ao cancelar um ingresso, o assento voltasse a ficar disponível.
Consegui resolver essa dificuldade utilizando o set para controlar os assentos, a lista para registrar as vendas e o dicionário para organizar as informações de cada compra. Também utilizei o ID para localizar a venda que seria cancelada e liberar o assento correspondente.

## Declaração de uso de Inteligência Artificial
Marque UMA opção:

- [X] Declaro que NÃO utilizei nenhuma ferramenta de IA neste projeto.
- [ ] Declaro que utilizei IA apenas para os fins permitidos, conforme abaixo:

| Integrante | Ferramenta | Data | Pergunta feita (copie exatamente) | O que fez com a resposta |
|------------|------------|------|-----------------------------------|--------------------------|
|            |            |      |                                   |                          |

Declaramos que todo o código deste repositório foi escrito pelos integrantes do grupo.
