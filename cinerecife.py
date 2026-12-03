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
    
# MENU PRINCIPAL
while True:   # usei para que o menu aparecer de forma contínua
  print("=====CINERECIFE=====")
  print("1 - Listar filmes em cartaz ")
  print("2 - Cadastrar filmes")
  print("3 - Remover filme")
  print("4 - Buscar filme por gênero")
  print("0 -  Sair")
#Estrutura:
  escolha = input("Escolha uma opção: ")

  if escolha == "1":
      listar_filmes()
  elif escolha == "2":
    cadastrar_filme()
  elif escolha == "3":
    remover_filme()
  elif escolha == "4":
    buscar_genero()
  elif escolha == "0":
    print("Sair do Cinerecife ")
    break #como o usuário sairá do sistema, ele precisa ser interrompido na hora
    
  else:
    print("Escolha inválida!! Tente novamente...") #para caso o usuário escolher qualquer número diferente do que está sendo sugerido

