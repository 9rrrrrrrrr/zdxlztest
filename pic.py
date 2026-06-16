from itertools import product

# 定义算法类别
rsa_algorithms = ['RSA-2048', 'RSA-3072', 'RSA-7680', 'RSA-15360']
ecc_algorithms = ['ECC-256', 'ECC-384', 'ECC-512']
sm2_algorithms = ['SM2']

# 生成所有排列组合
all_combinations = []

# 一层组合
for rsa in rsa_algorithms:
    all_combinations.append([rsa])

for ecc in ecc_algorithms:
    all_combinations.append([ecc])

for sm2 in sm2_algorithms:
    all_combinations.append([sm2])

# 二层组合
for rsa, ecc in product(rsa_algorithms, ecc_algorithms):
    all_combinations.append([rsa, ecc])

for rsa, sm2 in product(rsa_algorithms, sm2_algorithms):
    all_combinations.append([rsa, sm2])

for ecc, sm2 in product(ecc_algorithms, sm2_algorithms):
    all_combinations.append([ecc, sm2])

# 三层组合
for rsa, ecc, sm2 in product(rsa_algorithms, ecc_algorithms, sm2_algorithms):
    all_combinations.append([rsa, ecc, sm2])

# 打印所有组合
for combination in all_combinations:
    print(combination)
print(all_combinations)
