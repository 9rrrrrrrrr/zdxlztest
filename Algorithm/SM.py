from fastgm import SM2,SM3,SM4
import json
import time
sk, pk = SM2.generate_key()  # sk为私钥，pk为公钥，均为hex格式

def encrypt_sm2(data):
    #sk, pk = SM2.generate_key()
    data = data.encode()
    sm2 = SM2()
    enc = sm2.encrypt(pk, data)
    print('sm2')
    return enc

def decrypt_sm2(enc):
    sm2 = SM2()
    dec = sm2.decrypt(sk, enc)
    print('sm2')
    return dec
    # print(dec)
def encrypt_sm3(data):
    data = data.encode()
    enc = SM3().hash(data)
    print('sm3')
    return enc

def encrypt_sm4(data):
    data = data.encode()
    key = SM4.generate_key()  # key为16位bytes数组
    sm4 = SM4(key, padding='pkcs7')  # 初始化, padding可选zero, pkcs7。gmssl-python库默认为pkcs7
    iv = b'2' * 16
    enc = sm4.encrypt_cbc(iv,data)  # 加密
    #dec = sm4.decrypt_ecb(enc)
    #print(dec)
    return enc
'''
data = '123456'
enc = encrypt_sm4(data)
print(enc)
'''