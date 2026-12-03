PRECO_INTEIRA = 32.00         # valor da sua variante
CAPACIDADE = 50               # valor da sua variante
CLASSIFICACOES_VALIDAS = (0, 10, 12, 14, 16, 18)   # 0 = Livre

filmes = [
    {"codigo": 101, "titulo": "Maré Alta no Capibaribe", "genero": "Drama",
     "classificacao": 12, "duracao": 110, "sessoes": ("14:00", "19:00"),
     "ocupados": {"14:00": set(), "19:00": set()}},
    {"codigo": 102, "titulo": "Robôs do Sertão", "genero": "Ficção científica",
     "classificacao": 10, "duracao": 95, "sessoes": ("15:30", "18:00", "20:30"),
     "ocupados": {"15:30": set(), "18:00": set(), "20:30": set()}},
    {"codigo": 103, "titulo": "O Segredo do Casarão", "genero": "Terror",
     "classificacao": 16, "duracao": 102, "sessoes": ("21:00",),
     "ocupados": {"21:00": set()}},
    {"codigo": 104, "titulo": "Frevo no Pé", "genero": "Comédia",
     "classificacao": 0, "duracao": 88, "sessoes": ("13:00", "16:00"),
     "ocupados": {"13:00": set(), "16:00": set()}},
  {"codigo": 105, "titulo": "Stray Kids: The DominATE Experience", "genero": "Documentario","classificacao": 12, "duracao": 144, "sessoes": ("16:00", "19:00"),"ocupados": {"16:00": set(), "19:00": set()}}
]

vendas = []   # cada venda será um dictionary
#Gisely Rocha:
#Função para listar filmes
def listar_filmes(): # Esse seria para organizar em ordem álfabética, os títulos
  filmes_ord = sorted(filmes,key = lambda filme: filme["titulo"])

  for filme in filmes_ord: #pecorre a lista de filmes
    print("------------------------------")
    print("Código:", filme["codigo"])
    print("Título", filme["titulo"])
    print("Gênero", filme["genero"])
    print("Classificação", filme["classificacao"])
    #cálculo para declarar horas e minutos
    horas = filme["duracao"] // 60 #para dividir/horas inteiras
    minutos = filme["duracao"] % 60 #resto da divisão,minutos
    print("Duração",f"{horas}h{minutos:02d}min")
    #esse for seria para pecorrer os horários disponíveis 
    for sessao in filme["sessoes"]:
      ocupados= len(filme["ocupados"][sessao])
      livres = CAPACIDADE - ocupados #para saber quantos assentos tem disponíveis 
      print("Sessão", sessao)
      print("Assentos disponíveis", livres)

# para cadastrar os filmes:
def cadastrar_filme():
  print("======CADASTRAR FILME======")
  codigo = int(input("Digite o código do filme desejado: "))
  titulo = input("Digite o Titulo do filme desejado: ")
  genero = input("Digite o Gênero do filme desejado: ")
  classificacao = int(input("Digite a classificação do filme"))
  duracao = int(input("Digite a duração do filme (em minutos ): "))
#como o código não pode se repetir, preciso verificar se já existe:
  for filme in filmes:
    if filme["codigo"] == codigo:
      print("Esse código já está registrado em um filme")
      return #para encerrar a função, caso exista esse código repetido
#o titulo não pode ficar vazio , preciso afazer a verificação
    if titulo.strip() == "": #strip- remove espaços em branco, do começo e do final
      print("O título não pode ficar vazio!")
      return
#validar classificação:
    if classificacao not in CLASSIFICACOES_VALIDAS: #para verificar se estar dentro da tupla
      print("Classificação inválida")
      return
#verificar duração do tempo:
    if duracao < 60 or duracao > 240:
      print("A duração deve ser entre 60 e 240 minutos")
      return
#verificar quantidades de sessões:
    qtd_sessoes = int(input("Quantas sessões o filme terá?")) 
    
    if qtd_sessoes < 1 or qtd_sessoes >4:
      print("O filme deve ter de 1 á 4 sessões!")
      return
 # guardar horários das sessões:
    sessoes_lista = [] #lista vazia

    for i in range(qtd_sessoes):
      horario= input(f"Digite o horário da sessão {i + 1} (HH:MM): ")
      sessoes_lista.append(horario) #adicionar o horário na nossa lista
#Letícia Rocha:
    sessoes = tuple(sessoes_lista) #tranformar a lista em tupla, para não alterar mais os elementos
    ocupados = {} #dicionário vazio?
    for sessao in sessoes:
        ocupados[sessao] = set() 
      
    novo_filme = {
        "codigo" : codigo,
        "titulo" : titulo,
        "genero" : genero,
        "classificacao" : classificacao,
        "duracao" : duracao,
        "sessoes" : sessoes,
        "ocupados" : ocupados
      }
    filmes.append(novo_filme)
    print("Filme aicionado com sucesso!")
#Letícia Rocha:

#Remover filme
def remover_filme():
    print("======REMOVER FILME======")

    codigo = int(input("Digite o código do filme que deseja remover: "))
    nome_filme = buscar_filme(filmes, codigo)

    if nome_filme is None:
        print("Filme não encontrado!")
        return
    print("Filme encontrado!", nome_filme)
#para ver se exite vendas 
    for venda in vendas:
        if venda["codigo_filme"] == codigo:
            print("Remoção indisponível, o filme já possui vendas!")
            return
#para remover o filme da lista
    for filme in filmes:
        if filme["codigo"] == codigo:
            filmes.remove(filme)
            print("Filme removido!")
            return
        
#para buscar filme pelo código
def buscar_filme(filmes, codigo):
  for filme in filmes:
    if filme["codigo"] == codigo:
      return filme["titulo"] #retornar o titulo do filme
  return None #para quando não encontrar o filme 

#para bucar filme por gênero
def buscar_genero():
  print("======BUSCAR POR GÊNERO======")
  genero_busca = input("Digite o gênero do filme: ")
#lambda pequena função para comparar os gêneros
  resultado = filter(lambda filme:filme["genero"].lower() == genero_busca.lower(),filmes)
  encontrou = False #caso não enconte

  for filme in resultado:
    encontrou = True #caso encontre
    print("Código:", filme["codigo"])
    print("Título:", filme["titulo"])
    print("Gênero:", filme["genero"])
  if not encontrou:
    print("Filme não encontrado!")
      
 #Julia Beatriz

PRECO_INTEIRA = 32.00
CAPACIDADE = 50
CLASSIFICACOES_VALIDAS = (0, 10, 12, 14, 16, 18)
filmes = [
    {"codigo": 101, "titulo": "Maré Alta no Capibaribe", "genero": "Drama",
     "classificacao": 12, "duracao": 110, "sessoes": ("14:00", "19:00"),
     "ocupados": {"14:00": set(), "19:00": set()}},
    {"codigo": 102, "titulo": "Robôs do Sertão", "genero": "Ficção científica",
     "classificacao": 10, "duracao": 95, "sessoes": ("15:30", "18:00", "20:30"),
     "ocupados": {"15:30": set(), "18:00": set(), "20:30": set()}},
    {"codigo": 103, "titulo": "O Segredo do Casarão", "genero": "Terror",
     "classificacao": 16, "duracao": 102, "sessoes": ("21:00",),
     "ocupados": {"21:00": set()}},
    {"codigo": 104, "titulo": "Frevo no Pé", "genero": "Comédia",
     "classificacao": 0, "duracao": 88, "sessoes": ("13:00", "16:00"),
     "ocupados": {"13:00": set(), "16:00": set()}},
    {"codigo": 105, "titulo": "Stray Kids: The DominATE Experience",
     "genero": "Documentário", "classificacao": 12, "duracao": 144,
     "sessoes": ("16:00", "19:00"),
     "ocupados": {"16:00": set(), "19:00": set()}}
]
vendas = []
# ========== FUNÇÕES AUXILIARES ==========
def ler_inteiro(mensagem, minimo=None, maximo=None):
    while True:
        try:
            numero = int(input(mensagem))
            if minimo is not None and numero < minimo:
                print("Valor abaixo do permitido!")
                continue
            if maximo is not None and numero > maximo:
                print("Valor acima do permitido!")
                continue
            return numero
        except ValueError:
            print("Digite um número inteiro válido!")
def ler_opcao(mensagem, opcoes):
    while True:
        opcao = input(mensagem).upper()
        if opcao in opcoes:
            return opcao
        print("Opção inválida!")
def buscar_filme(codigo):
    for filme in filmes:
        if filme["codigo"] == codigo:
            return filme
    return None
def mostrar_mapa_assentos(ocupados):
    print("\n====== MAPA DE ASSENTOS ======")
    for numero in range(1, CAPACIDADE + 1):
        if numero in ocupados:
            print("[XX]", end=" ")
        else:
            print(f"[{numero:02d}]", end=" ")
        if numero % 10 == 0:
            print()
    print("XX = Assento ocupado")
def calcular_preco(tipo, dia_promocional):
    if tipo == "M":
        valor = PRECO_INTEIRA / 2
    else:
        valor = PRECO_INTEIRA
    if dia_promocional:
        valor = valor * 0.5
    return valor
# ========== LISTAR FILMES ==========
def listar_filmes():
    print("\n====== FILMES EM CARTAZ ======")
    filmes_ord = sorted(filmes, key=lambda filme: filme["titulo"])
    for filme in filmes_ord:
        print("------------------------------")
        print("Código:", filme["codigo"])
        print("Título:", filme["titulo"])
        print("Gênero:", filme["genero"])
        print("Classificação:", filme["classificacao"])
        horas = filme["duracao"] // 60
        minutos = filme["duracao"] % 60
        print("Duração:", f"{horas}h{minutos:02d}min")
        for sessao in filme["sessoes"]:
            ocupados = len(filme["ocupados"][sessao])
            livres = CAPACIDADE - ocupados
            print("Sessão:", sessao)
            print("Assentos disponíveis:", livres)
# ========== CADASTRAR FILME ==========
def cadastrar_filme():
    print("\n====== CADASTRAR FILME ======")
    codigo = ler_inteiro("Digite o código do filme: ")
    if buscar_filme(codigo) is not None:
        print("Esse código já está registrado!")
        return
    titulo = input("Digite o título do filme: ").strip()
    if titulo == "":
        print("O título não pode ficar vazio!")
        return
    genero = input("Digite o gênero do filme: ").strip()
    if genero == "":
        print("O gênero não pode ficar vazio!")
        return
    classificacao = ler_inteiro("Digite a classificação do filme: ")
    if classificacao not in CLASSIFICACOES_VALIDAS:
        print("Classificação inválida!")
        return
    duracao = ler_inteiro("Digite a duração em minutos: ", 60, 240)
    qtd_sessoes = ler_inteiro(
        "Quantas sessões o filme terá? ", 1, 4
    )
    sessoes_lista = []
    for i in range(qtd_sessoes):
        horario = input(
            f"Digite o horário da sessão {i + 1} (HH:MM): "
        )
        if len(horario) != 5 or horario[2] != ":":
            print("Horário inválido!")
            return
        try:
            hora, minuto = map(int, horario.split(":"))
            if hora < 0 or hora > 23 or minuto < 0 or minuto > 59:
                print("Horário inválido!")
                return
        except ValueError:
            print("Horário inválido!")
            return
        if horario in sessoes_lista:
            print("Essa sessão já foi cadastrada!")
            return
        sessoes_lista.append(horario)
    sessoes = tuple(sessoes_lista)
    ocupados = {}
    for sessao in sessoes:
        ocupados[sessao] = set()
    novo_filme = {
        "codigo": codigo,
        "titulo": titulo,
        "genero": genero,
        "classificacao": classificacao,
        "duracao": duracao,
        "sessoes": sessoes,
        "ocupados": ocupados
    }
    filmes.append(novo_filme)
    print("Filme adicionado com sucesso!")
# ========== REMOVER FILME ==========
def remover_filme():
    print("\n====== REMOVER FILME ======")
    codigo = ler_inteiro("Digite o código do filme: ")
    filme = buscar_filme(codigo)
    if filme is None:
        print("Filme não encontrado!")
        return
    print("Filme encontrado:", filme["titulo"])
    for venda in vendas:
        if venda["codigo_filme"] == codigo:
            print("Remoção indisponível, o filme já possui vendas!")
            return
    filmes.remove(filme)
    print("Filme removido com sucesso!")
# ========== BUSCAR FILME POR GÊNERO ==========
def buscar_genero():
    print("\n====== BUSCAR POR GÊNERO ======")
    genero_busca = input("Digite o gênero do filme: ")
    resultado = filter(
        lambda filme: filme["genero"].lower() == genero_busca.lower(),
        filmes
    )
    encontrou = False
    for filme in resultado:
        encontrou = True
        print("------------------------------")
        print("Código:", filme["codigo"])
        print("Título:", filme["titulo"])
        print("Gênero:", filme["genero"])
    if not encontrou:
        print("Filme não encontrado!")
# ========== VENDAS ==========
def vender_ingressos():
    print("\n====== VENDER INGRESSOS ======")
    codigo = ler_inteiro("Código do filme: ")
    filme = buscar_filme(codigo)
    if filme is None:
        print("Filme não encontrado!")
        return
    print("Filme:", filme["titulo"])
    i = 1
    for sessao in filme["sessoes"]:
        livres = CAPACIDADE - len(filme["ocupados"][sessao])
        print(i, "-", sessao, "| Assentos disponíveis:", livres)
        i += 1
    escolha = ler_inteiro(
        "Escolha a sessão: ", 1, len(filme["sessoes"])
    )
    sessao = filme["sessoes"][escolha - 1]
    ocupados = filme["ocupados"][sessao]
    if len(ocupados) >= CAPACIDADE:
        print("Sessão lotada!")
        return
    idade = ler_inteiro("Idade do cliente: ", 0)
    if idade < filme["classificacao"]:
        print(
            "Venda bloqueada: filme para maiores de",
            filme["classificacao"], "anos."
        )
        return
    mostrar_mapa_assentos(ocupados)
    while True:
        assento = ler_inteiro("Escolha o assento: ")
        if assento < 1 or assento > CAPACIDADE:
            print("Assento inválido!")
            continue
        elif assento in ocupados:
            print("Assento já ocupado!")
            continue
        else:
            break
    tipo = ler_opcao(
        "Ingresso inteira ou meia? (I/M): ", ("I", "M")
    )
    dia_promocional = ler_opcao(
        "Hoje é terça-feira? (S/N): ", ("S", "N")
    )
    dia_promocional = dia_promocional == "S"
    valor = calcular_preco(tipo, dia_promocional)
    ocupados.add(assento)
    if len(vendas) == 0:
        id_venda = 1
    else:
        maior_id = vendas[0]["id"]
        for venda in vendas:
            if venda["id"] > maior_id:
                maior_id = venda["id"]
        id_venda = maior_id + 1
    nova_venda = {
        "id": id_venda,
        "codigo_filme": codigo,
        "titulo": filme["titulo"],
        "sessao": sessao,
        "assento": assento,
        "tipo": tipo,
        "valor": valor
    }
    vendas.append(nova_venda)
    print("\n====== COMPROVANTE ======")
    print("ID da venda:", id_venda)
    print("Filme:", filme["titulo"])
    print("Sessão:", sessao)
    print("Assento:", assento)
    print("Tipo:", "Inteira" if tipo == "I" else "Meia")
    print(f"Valor: R$ {valor:.2f}")
# ========== CANCELAMENTO ==========
def cancelar_venda():
    print("\n====== CANCELAR INGRESSO ======")
    id_venda = ler_inteiro("ID da venda: ")
    venda_encontrada = None
    for venda in vendas:
        if venda["id"] == id_venda:
            venda_encontrada = venda
            break
    if venda_encontrada is None:
        print("Venda não encontrada!")
        return
    filme = buscar_filme(venda_encontrada["codigo_filme"])
    if filme is not None:
        filme["ocupados"][venda_encontrada["sessao"]].discard(
            venda_encontrada["assento"]
        )
    vendas.remove(venda_encontrada)
    print("Venda cancelada com sucesso!")
    print("Filme:", venda_encontrada["titulo"])
    print("Assento liberado:", venda_encontrada["assento"])
    print(
        f"Valor cancelado: R$ {venda_encontrada['valor']:.2f}"
    )

  #Juan Felipe
  #desculpa por muita falta de comentarios do codigo, eu estou com minha cabeça a mil e não consegui comentar tudo
  #para a bomboniere
produtos = {
    "pipoca": {"nome": "Pipoca média", "preco": 18.00, "estoque": 30},
    "refri": {"nome": "Refrigerante 500 ml", "preco": 9.00, "estoque": 40},
    "agua": {"nome": "Água 500 ml", "preco": 5.00, "estoque": 25},
    "chocolate": {"nome": "Chocolate", "preco": 7.50, "estoque": 20},
}

vendas_bomboniere = []


def vender_bomboniere(produtos, vendas_bomboniere):
  print("\n======BOMBONIERE======")
  #percorre o dicionario de produtos
  for codigo, produto in produtos.items(): 
    print("-----------------------------")
    print("Item:", codigo)
    print("Produto:", produto["nome"])
    print("Preço: R$", produto["preco"])
    print("Estoque:", produto["estoque"])

  carrinho = [] #armazena os produtos
  total = 0 #acumula o valor total da compra
  
  while True: 
      escolha = input("\nDigite o item desejado ou N para sair: ").lower()

      if escolha == "n":
          break 

      if escolha not in produtos:
          print("Item não encontrado")
          continue

      quantidade = int(input("Digite a quantidade do item: "))
      if quantidade <= 0:
          print("Quantidade inválida")
          continue

      produto = produtos[escolha]
      if quantidade > produto["estoque"]:
          print("Estoque insuficiente")
          continue
      subtotal = produto["preco"] * quantidade
    #aqui adciona um produto ao carrinho e o subtotal
      carrinho.append({
          "codigo": escolha,
          "produto": produto["nome"],
          "quantidade": quantidade,
          "subtotal": subtotal
      })
      #aqui mostra o total da compra
      total += subtotal
    
      print("Item adcionado ao carrinho")
    
    #se a pessoa quiser adicionar mais itens ao carrinho
      continuar = input("Deseja adicionar mais itens? (s/n): ").lower()
      if continuar != "s":
            break
  #aqui checa se tem algo no carrinho para retornar ao usuario 
  if len(carrinho) > 0:
        combo_carrinho = set()

        for item in carrinho:
            combo_carrinho.add(item["codigo"])

        # verifica se o carrinho tem pipoca e refrigerante
        desconto = 0

        if "pipoca" in combo_carrinho and "refri" in combo_carrinho:
            desconto = total * 0.10
            total -= desconto

            print("\nCombo identificado!")
            print("Desconto de 10% aplicado!")
          
        print("\n====== RESUMO DA COMPRA ======")

        for item in carrinho:
            print(item["produto"])
            print("Quantidade:", item["quantidade"])
            print(f"Subtotal: R$ {item['subtotal']:.2f}")

        print("----------------------")
        if desconto > 0:
            print(f"Desconto: R$ {desconto:.2f}")
        print(f"TOTAL: R$ {total:.2f}")
    
        #coloquei essa opção para que a pessoa confirme que quer finalizar a compra
        finalizar = input("Deseja finalizar compra (s/n)? ").lower()

        if finalizar == "s":
          for item in carrinho:
                for produto in produtos.values():
                    if produto["nome"] == item["produto"]:
                        produto["estoque"] -= item["quantidade"]
                      
          vendas_bomboniere.append({
            "itens": carrinho,
            "total": total
          })
          print("Compra finalizada")
        else:
            print("Compra cancelada")

  else:
      print("Nenhum produto foi selecionado.")

def gerar_relatorio(filmes, vendas, bomboniere=None):
  if bomboniere is None:
    bomboniere = vendas_bomboniere
  
  print("\n======RELATORIO DA BILHETERIA======")

  total = 0
  
  
  if len(vendas) == 0:
    print("Nenhum ingresso vendido")
  else:
    total = sum([venda["valor"] for venda in vendas])
    inteiras = len([venda for venda in vendas if venda["tipo"] == "I"])
    meias = len([venda for venda in vendas if venda["tipo"] == "M"])

  print(f"Total arrecadado: R$ {total:.2f}")
  print("Ingressos vendidos:", len(vendas))
  print("Inteiras:", inteiras)
  print("Meias:", meias)

  contagem = {}
  for venda in vendas:
    titulo = venda["titulo"]
    contagem[titulo] = contagem.get(titulo, 0) + 1

  print("\nIngressos por filme:")
  for titulo in sorted(contagem):
    print(f"{titulo}: {contagem[titulo]}")

    maisingressos = max(contagem.values())
    filmeMI = [titulo for titulo in contagem if contagem[titulo] == maisingresso]
    print("\nFilme com mais ingressos vendidos:")
    for titulo in sorted(filmeMI):
      print(f" {titulo} ({maisingressos} ingressos)")

    print("\nTaxa de ocupação (%) de cada sessão de cada filme:")
    for filme in filmes:
        print(" ", filme["titulo"])
        for sessao in filme["sessoes"]:
            ocupados = len(filme["ocupados"][sessao])
            taxa = ocupados / CAPACIDADE * 100
            print(f"    {sessao}: {taxa:.1f}% ({ocupados}/{CAPACIDADE})")
          
    generos = set()
    for filme in filmes:
        generos.add(filme["genero"])

    print("\nGeneros em cartaz:")
    for genero in sorted(generos):
        print(" ", genero)

    reajustes = list(map(lambda venda: venda["valor"] * 1.10, vendas))

    print("\nReajuste (Simulação, +10%):")
    for i in range(len(vendas)):
        print(f"  Venda {vendas[i]['id']}: R$ {vendas[i]['valor']:.2f} -> R$ {reajustes[i]:.2f}")
    print(f"  Total com reajuste: R$ {sum(reajustes):.2f}")

    total_da_bomboniere = 0

    print("\nBomboniere: ")
    if len(bomboniere) == 0:
      print("Não houve vendas na bomboniere")
    else:
      total_da_bomboniere = sum([venda["total"] for venda in bomboniere])
      print(f"Total da bomboniere: R$ {total_bomboniere:.2f}")

      quantidades = {}
      for venda in bomboniere:
        for item in venda["itens"]:
          nome = item["produto"]
          quantidades[nome] = quantidades.get(nome, 0) + item["quantidade"]

    maisvendido = max(quantidades.values())
    produtoMV = [nome for nome in quantidades if quantidades[nome] == maisvendido]
    print("Produto mais vendido:")
    for nome in sorted(produtoMV):
      print(f" {nome} ({maisvendido} un.)")
  total_geral = total + total_bomboniere
  print("\n======TOTAL GERAL DO CINEMA======")
  print(f"Ingressos: R$ {total:.2f}")
  print(f"Bomboniere: R$ {total_bomboniere:.2f}")
  print(f"TOTAL GERAL: R$ {total_geral:.2f}")
# ========== MENU PRINCIPAL ==========
def menu():
    while True:
        print("\n========== CINERECIFE ==========")
        print("1 - Listar filmes em cartaz")
        print("2 - Cadastrar filmes")
        print("3 - Remover filme")
        print("4 - Buscar filme por gênero")
        print("5 - Comprar ingresso")
        print("6 - Cancelar ingresso")
        print("7 - Bomboniere")
        print("8 - Relatório do cinema")
        print("0 - Sair")
        escolha = input("Escolha uma opção: ")
        if escolha == "1":
            listar_filmes()
        elif escolha == "2":
            cadastrar_filme()
        elif escolha == "3":
            remover_filme()
        elif escolha == "4":
            buscar_genero()
        elif escolha == "5":
            vender_ingressos()
        elif escolha == "6":
            cancelar_venda()
        elif escolha == "7":
            vender_bomboniere(produtos, vendas_bomboniere)
        elif escolha == "8":
            gerar_relatorio(filmes, vendas)
        elif escolha == "0":
            print("Saindo do CINERECIFE!")
            break
        else:
            print("Opção inválida! Tente novamente.")
# ========== INICIAR PROGRAMA ==========
menu()
