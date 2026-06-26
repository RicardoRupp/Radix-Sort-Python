# README — Radix Sort

```md
# Radix Sort em Python

## Descrição
Este projeto implementa o algoritmo **Radix Sort** utilizando o método auxiliar **Counting Sort**.

O Radix Sort ordena números inteiros processando cada dígito individualmente, iniciando pelos menos significativos.

## Funcionamento
1. Identifica o maior número.
2. Ordena os elementos pelo dígito das unidades.
3. Repete para dezenas, centenas e demais posições.
4. Finaliza quando todos os dígitos forem processados.

## Estrutura do código

- `countingSort(arr, exp1)`
  - Ordenação auxiliar por dígitos.

- `radixSort(arr)`
  - Controla o processo completo.

- Código principal
  - Recebe dados do usuário.
  - Executa a ordenação.
  - Exibe resultado.

## Como executar

```bash
python radix.py
