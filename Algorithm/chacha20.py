'''
key：要使用的密钥。密钥是一个字节串（bytes），长度固定为 32 字节。
nonce：使用的随机数。这个参数是一个字节串（bytes），长度可以是 8 字节或 12 字节。
'''
from Crypto.Cipher import ChaCha20
from Crypto.Random import get_random_bytes

def encrypt_chacha20(data):

    # 生成随机密钥和随机 nonce
    key = get_random_bytes(32)
    nonce = get_random_bytes(12)

    cipher = ChaCha20.new(key=key, nonce=nonce)# 创建 ChaCha20 加密器对象
    #plaintext = b"Hello, World!"# 要加密的明文
    plaintext = bytes(data,encoding = 'utf-8')
    ciphertext = cipher.encrypt(plaintext) # 加密明文

    decrypt_cipher = ChaCha20.new(key=key, nonce=nonce) # 创建新的 ChaCha20 加密器对象，使用相同的密钥和 nonce
    decrypted_data = decrypt_cipher.decrypt(ciphertext) # 解密密文
    return ciphertext.hex()

    #print('原始数据:', plaintext)
    #print('加密后:', ciphertext.hex())
    #print('解密后:', decrypted_data)


