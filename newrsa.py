from itertools import combinations

# 定义算法类别
rsa_algorithms = ['RSA-2048', 'RSA-3072', 'RSA-7680', 'RSA-15360']
ecc_algorithms = ['ECC-256', 'ECC-384', 'ECC-512']
sm2_algorithms = ['SM2']

# 生成一到三层的组合
combinations_list = []

# 一层组合
for rsa in rsa_algorithms:
    combinations_list.append([rsa])

for ecc in ecc_algorithms:
    combinations_list.append([ecc])

for sm2 in sm2_algorithms:
    combinations_list.append([sm2])

# 二层组合
for rsa_comb in combinations(rsa_algorithms, 2):
    combinations_list.append(list(rsa_comb))

for ecc_comb in combinations(ecc_algorithms, 2):
    combinations_list.append(list(ecc_comb))

for sm2_comb in combinations(sm2_algorithms, 2):
    combinations_list.append(list(sm2_comb))

# 三层组合
for rsa_comb in combinations(rsa_algorithms, 3):
    combinations_list.append(list(rsa_comb))

for ecc_comb in combinations(ecc_algorithms, 3):
    combinations_list.append(list(ecc_comb))

for sm2_comb in combinations(sm2_algorithms, 3):
    combinations_list.append(list(sm2_comb))

# 打印结果
print(combinations_list)
