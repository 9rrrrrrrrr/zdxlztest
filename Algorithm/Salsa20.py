'''
key：Salsa20 密钥，一个字节串（bytes）类型的密钥。密钥长度可以是 16 字节（128 位）或 32 字节（256 位）。
nonce：Salsa20 随机数，一个字节串（bytes）类型的随机数。它用于与密钥一起生成加密流。
'''

from Crypto.Cipher import Salsa20
from Crypto.Random import get_random_bytes
def encrypt_salsa20(num,data):

    #key = b'0123456789abcdef'  # 16 字节密钥
    key = get_random_bytes(num)
    #nonce = b'87654321'  # 8 字节随机数
    nonce = get_random_bytes(8)
    #plaintext = b'Hello, world!'# 明文数据
    plaintext = bytes(data, encoding='utf-8')
    cipher = Salsa20.new(key,nonce)  # 创建 Salsa20 加密器对象
    ciphertext = cipher.encrypt(plaintext)  # 加密

    decrypt_cipher = Salsa20.new(key,nonce)  # 创建 Salsa20 加密器对象
    decrypted = decrypt_cipher.decrypt(ciphertext)  # 解密

    #print('原始数据:', plaintext)
    #print('加密后:', ciphertext.hex())
    #print('解密后:', decrypted)
    return ciphertext.hex()


