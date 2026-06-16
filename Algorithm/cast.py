from Crypto.Cipher import CAST
from Crypto.Random import get_random_bytes
from Crypto.Util.Padding import pad, unpad

def encrypt_cast(data):

    key = get_random_bytes(16)  # 生成随机密钥
    #plaintext = b"Hello, World!"  # 要加密的明文
    plaintext = bytes(data,encoding = 'utf-8')

    # 创建 CAST 加密器对象，使用 CBC 模式和随机的初始化向量
    cipher = CAST.new(key, mode=CAST.MODE_CBC, iv=get_random_bytes(8))
    padded_plaintext = pad(plaintext, cipher.block_size)  # 填充明文数据
    #print(padded_plaintext)
    ciphertext = cipher.encrypt(padded_plaintext)  # 加密明文
    decipher = CAST.new(key, mode=CAST.MODE_CBC, iv=cipher.iv)  # 创建 CAST 加密器对象
    decrypted = decipher.decrypt(ciphertext)  # 解密数据
    decrypted_data = unpad(decrypted, cipher.block_size)  # 去除填充

    #print('原始数据:', data)
    #print('加密后:', ciphertext.hex())
    #print('解密后:', decrypted_data)
    return ciphertext.hex()