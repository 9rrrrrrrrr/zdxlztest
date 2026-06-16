from pysmx.SM2 import generate_keypair
len_para = 64
pk, sk = generate_keypair(len_para)
print(pk)
print(sk)