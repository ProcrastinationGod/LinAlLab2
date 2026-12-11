import numpy as np

A = np.array([
    [1, 2, 1],
    [0, 1, 3],
    [1, 2, 2]
])

numbers = [4, 13, 1, 3, 15, 29, 11, 34, 14, 10, 15, 16, 18]

while len(numbers) % 3 != 0:
    numbers.append(34)

blocks = np.array(numbers).reshape(-1, 3)
print("Блоки по 3 числа:")
print(blocks)

P = blocks.T
print("Матрица P:")
print(P)

C = A @ P
print("Матрица C:")
print(C)

ciphertext = C.T.flatten().tolist()
print("Шифротекст:")
print(ciphertext)
