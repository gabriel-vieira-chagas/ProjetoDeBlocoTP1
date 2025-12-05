import time

def imprimir_string(strings):
    for string in strings:
        print(string)

def carregar_listagem(caminho):
    dados = []
    try:
        with open(caminho, "r") as arquivo:
            for linha in arquivo:
                dados.append(linha.strip())
    except FileNotFoundError:
        print("Erro: arquivo não localizado:", caminho)
    return dados


arquivo_entrada = "output.txt"
lista_original = carregar_listagem(arquivo_entrada)

imprimir_string(lista_original)

def salvar_em_arquivo(itens, caminho):
    with open(caminho, "w") as arq:
        for elemento in itens:
            arq.write(str(elemento) + "\n")


def bubble_sort(valores):
    arr = valores.copy()
    tam = len(arr)

    for i in range(tam):
        houve_troca = False
        for j in range(0, tam - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                houve_troca = True

        if not houve_troca:
            break

    return arr


inicio = time.time()
ordenado_bubble = bubble_sort(lista_original)
duracao = time.time() - inicio

salvar_em_arquivo(ordenado_bubble, "resultado_bubble.txt")

print("\n==============================")
print("Método: Bubble Sort")
print(f"Tempo total gasto: {duracao} segundos")
print(f"Quantidade de linhas: {len(ordenado_bubble)}")


def selection_sort(valores):
    arr = valores.copy()
    tam = len(arr)

    for i in range(tam):
        indice_menor = i
        for j in range(i + 1, tam):
            if arr[j] < arr[indice_menor]:
                indice_menor = j

        arr[i], arr[indice_menor] = arr[indice_menor], arr[i]

    return arr


inicio = time.time()
ordenado_selection = selection_sort(lista_original)
duracao = time.time() - inicio

salvar_em_arquivo(ordenado_selection, "resultado_selection.txt")

print("\n==============================")
print("Método: Selection Sort")
print(f"Tempo total gasto: {duracao} segundos")
print(f"Quantidade de linhas: {len(ordenado_selection)}")


def insertion_sort(valores):
    arr = valores.copy()
    tam = len(arr)

    for i in range(1, tam):
        atual = arr[i]
        j = i - 1

        while j >= 0 and arr[j] > atual:
            arr[j + 1] = arr[j]
            j -= 1

        arr[j + 1] = atual

    return arr


inicio = time.time()
ordenado_insertion = insertion_sort(lista_original)
duracao = time.time() - inicio

salvar_em_arquivo(ordenado_insertion, "resultado_insertion.txt")

print("\n==============================")
print("Método: Insertion Sort")
print(f"Tempo total gasto: {duracao} segundos")
print(f"Quantidade de linhas: {len(ordenado_insertion)}")
