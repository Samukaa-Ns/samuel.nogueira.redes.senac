alunos = [
   { 
      "nome": "Samuel",
      "idade": 18,
      "altura": 1.85,
      "ativo": True,
      "avaliacoes": [5.7, 9.0, 6.2]
   },
   { 
      "nome": "Arthur",
      "idade": 20,
      "altura": 1.75,
      "ativo": True,
      "avaliacoes":[10.0, 9.0, 9.5]    
  },
  {
      "nome": "Guilherme",
      "idade": 21,
      "altura": 1.78,
      "ativo": True,
      "avaliacoes": [5.6, 7.8, 9.5]

  },
  {   
      "nome": "Elen",
      "idade": 20,
      "altura":  1.60,
      "ativo": False,
      "avaliacoes": [4.0, 5.8, 2.5]
  },
  {
      "nome": "João",
      "idade": 22,
      "altura": 1.90,
      "ativo": False,
      "avaliacoes": [1.0, 2.5, 4.8]
  } 

]

def calcular_media(avaliacoes):
    return sum(avaliacoes) / len(avaliacoes)

def exibir_alunos(alunos):
    for aluno in alunos:
        print(f"Nome: {aluno['nome']}")
        print(f"Idade: {aluno['idade']}")
        print(f"Altura: {aluno['altura']}")
        print(f"Ativo: {aluno['ativo']}")
        print(f"Média avaliações: {calcular_media(aluno['avaliacoes']):.2f}")
        print("-"*20)

def listar_ativos(alunos):
    ativos = [aluno for aluno in alunos if aluno['ativo']]
    return ativos

#exibir_alunos(alunos)

print(listar_ativos(alunos))