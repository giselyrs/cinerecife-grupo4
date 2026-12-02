PRECO_INTEIRA = 32.00          # valor da sua variante
CAPACIDADE = 50                # valor da sua variante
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
    {"codigo": 105, "titulo": "Stray Kids: The DominATE Experience", "genero": "Documentario", "classificacao": 12, "duracao": 144, "sessoes": ("16:00", "19:00"), "ocupados": {"16:00": set(), "19:00": set()}}
]

vendas = []   # cada venda será um dictionary

# funçao para listar filmes
def listar_filmes():    # organiza os títulos em ordem alfabética
    filmes_ord = sorted(filmes, key = lambda filme: filme["titulo"])
    for filme in filmes_ord:    # percorre a lista de filmes
      print("--------------------")
      print("Código: ", filme["codigo"])
      print("Título: ", filme["titulo"])
      print("Gênero: ", filme["genero"])
      print("Classificação: ", filme["classificacao"])
      # cálculo para declarar horas e minutos
      horas = filme["duracao"] // 60    # dividir horas inteiras
      minutos = filme["duracao"] % 60    # resto da divisão, minutos
      print("Duração", f"{horas}h{minutos:02d}min")    # para percorrer os horários disponíveis
      for sessao in filme["sessoes"]:
        ocupados = len(filme["ocupados"][sessao])
        livres = CAPACIDADE - ocupados    # para saber quantos tem disponíveis
        print("Sessão", sessao)
        print("Assentos disponíveis", livres)

# MENU PRINCIPAL
while True:    # usado para que o menu apareça de forma contínua
  print("=====CINERECIFE====")
  print("1 - Listar filmes em cartaz")
  print("2 - Cadastrar filmes")
  print("3 - Remover filme")
  print("4 - Buscar filme por gênero")
  print("0 - Sair")
# ESTRUTURA
  escolha = input("Escolha uma opção: ")
  if escolha == "1":
    listar_filmes()
  elif escolha == "2":
    print("Cadastrar filmes")
  elif escolha == "3":
    print("Remover filme")
  elif escolha == "4":
    print("Buscar filme por gênero")
  elif escolha == "0":
    print("Sair do Cinerecife"
    break    # como o usuário sairá do sistema, ele precisa ser interrompido na hora
  else:
    print("Escolha inválida! Tente novamente..."    # para caso o usuário escolher qualquer número diferente do que está sendo sugerido
