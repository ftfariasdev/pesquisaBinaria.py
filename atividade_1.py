# Atividade 1 - Pesquisa Binária 

# Reutilizei a função de pesquisa binária que fizemos em aula
def pesquisa_binaria(lista, item):

  lista.sort()

  baixo = 0
  alto = len(lista) - 1

  while baixo <= alto:
    meio = (baixo + alto) // 2
    chute = lista[meio]
    if chute == item:
      return lista[meio + 1 :] 
    elif chute > item:
      alto = meio - 1
    else:
      baixo = meio + 1
  return None


primos = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97]

print(pesquisa_binaria(primos, 67))