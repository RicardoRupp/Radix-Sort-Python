# Função para realizar Counting Sort
def countingSort(arr, exp1):

    n = len(arr)

    output = [0] * n

    count = [0] * 10

    # Conta ocorrências
    for i in range(n):
        index = arr[i] // exp1
        count[index % 10] += 1

    # Calcula posições
    for i in range(1, 10):
        count[i] += count[i - 1]

    # Monta vetor ordenado
    i = n - 1

    while i >= 0:

        index = arr[i] // exp1

        output[count[index % 10] - 1] = arr[i] #coloca na posição correta

        count[index % 10] -= 1 #atualiza a proxima posição disponivel para o digito

        i -= 1

    # Copia resultado
    for i in range(n):
        arr[i] = output[i]


# Função principal
def radixSort(arr):

    max1 = max(arr)

    exp = 1

    while max1 / exp >= 1:

        countingSort(arr, exp)

        exp *= 10


# Código principal

quantidade = int(input("Digite a quantidade de elementos: "))

arr = []

for i in range(quantidade):

    valor = int(input(f"Digite o {i+1}º valor: "))

    arr.append(valor)

radixSort(arr)

print("\nVetor ordenado:")

for i in range(len(arr)):
    print(arr[i], end=" ")