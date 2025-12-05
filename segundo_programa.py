import sys
import time
from collections import deque

def carregar_arquivo(caminho):
    registros = []
    try:
        with open(caminho, "r") as f:
            for linha in f:
                registros.append(linha.rstrip("\n\r"))
    except FileNotFoundError:
        print("Erro: arquivo não encontrado:", caminho)
    return registros

fonte = "output.txt"
registros = carregar_arquivo(fonte)

if len(registros) == 0:
    print("Nenhum registro lido. Verifique o arquivo e execute novamente.")
else:
    indices = [0, 99, 999, 4999, len(registros) - 1]

    inicio = time.perf_counter()
    tabela = {}
    for i, nome in enumerate(registros):
        tabela[i] = nome
    fim = time.perf_counter()
    tempo_criacao_tabela = fim - inicio

    memoria_tabela = sys.getsizeof(tabela)
    for k, v in tabela.items():
        memoria_tabela += sys.getsizeof(k) + sys.getsizeof(v)

    inicio = time.perf_counter()
    recuperados_tabela = {}
    for idx in indices:
        recuperados_tabela[idx] = tabela.get(idx)
    fim = time.perf_counter()
    tempo_recuperacao_tabela = fim - inicio

    print("\n========================")
    print("ESTRUTURA: Tabela (Hashtable)")
    print(f"Tempo para construir: {tempo_criacao_tabela:.6f} segundos")
    print(f"Tempo para recuperar posições: {tempo_recuperacao_tabela:.6f} segundos")
    print(f"Memória aproximada utilizada: {memoria_tabela} bytes")
    print("Itens obtidos:")
    for idx in indices:
        valor = tabela.get(idx)
        pos = idx + 1
        print(f"  Posição {pos}: {valor}")
    print()

    inicio = time.perf_counter()
    pilha = list(registros)
    fim = time.perf_counter()
    tempo_criacao_pilha = fim - inicio

    memoria_pilha = sys.getsizeof(pilha)
    for item in pilha:
        memoria_pilha += sys.getsizeof(item)

    inicio = time.perf_counter()
    recuperados_pilha = {}
    for idx in indices:
        recuperados_pilha[idx] = pilha[idx] if idx < len(pilha) else None
    fim = time.perf_counter()
    tempo_recuperacao_pilha = fim - inicio

    print("\n========================")
    print("ESTRUTURA: Pilha")
    print(f"Tempo para construir: {tempo_criacao_pilha:.6f} segundos")
    print(f"Tempo para recuperar posições: {tempo_recuperacao_pilha:.6f} segundos")
    print(f"Memória aproximada utilizada: {memoria_pilha} bytes")
    print("Itens obtidos:")
    for idx in indices:
        pos = idx + 1
        if idx < len(pilha):
            print(f"  Posição {pos}: {pilha[idx]}")
        else:
            print(f"  Posição {pos}: Não disponível")
    print()

    inicio = time.perf_counter()
    fila = deque(registros)
    fim = time.perf_counter()
    tempo_criacao_fila = fim - inicio

    memoria_fila = sys.getsizeof(fila)
    for item in fila:
        memoria_fila += sys.getsizeof(item)

    inicio = time.perf_counter()
    lista_fila = list(fila)
    recuperados_fila = {}
    for idx in indices:
        recuperados_fila[idx] = lista_fila[idx] if idx < len(lista_fila) else None
    fim = time.perf_counter()
    tempo_recuperacao_fila = fim - inicio

    print("\n========================")
    print("ESTRUTURA: Fila")
    print(f"Tempo para construir: {tempo_criacao_fila:.6f} segundos")
    print(f"Tempo para recuperar posições: {tempo_recuperacao_fila:.6f} segundos")
    print(f"Memória aproximada utilizada: {memoria_fila} bytes")
    print("Itens obtidos:")
    for idx in indices:
        pos = idx + 1
        if idx < len(lista_fila):
            print(f"  Posição {pos}: {lista_fila[idx]}")
        else:
            print(f"  Posição {pos}: Não disponível")
    print()
