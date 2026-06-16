'''
key：表示用于加密和解密的密钥。它应该是一个字节串（bytes）类型，长度可以是16、24或32字节，对应于AES-128、AES-192和AES-256的密钥长度。
mode：表示加密模式。它应该是AES.MODE_XXX常量之一，如AES.MODE_ECB、AES.MODE_CBC等。
use_aesni：一个布尔值，表示是否使用AES-NI硬件指令集加速加密和解密操作。默认值为True。
'''
from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from Crypto.Util.Padding import pad, unpad

def encrypt_aes(num,data):

    key = get_random_bytes(num)# 生成随机的16字节密钥16,24,32

    #plaintext = b'Hello, world!' #加密数据
    plaintext = bytes(data, encoding='utf-8')
    cipher = AES.new(key, AES.MODE_ECB) # 创建 AES 加密器对象
    padded_plaintext = pad(plaintext, AES.block_size)  # 填充明文数据

    ciphertext = cipher.encrypt(padded_plaintext)# 加密

    decrypted = cipher.decrypt(ciphertext)# 解密
    decrypted_data = unpad(decrypted, AES.block_size)# 去除填充

    #print('原始数据:', plaintext)
    #print('加密后:', ciphertext.hex())
    #print('解密后:', decrypted_data)
    return ciphertext.hex()
