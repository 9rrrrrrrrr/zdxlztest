from Crypto.Cipher import Blowfish
from Crypto.Random import get_random_bytes
from Crypto.Util.Padding import pad, unpad

def encrypt_blowfish(num,data):

    key = get_random_bytes(num)  # 生成随机密钥16-32

    #plaintext = b"Hello, World!"  # 要加密的明文
    plaintext = bytes(data, encoding='utf-8')
    # 创建 Blowfish 加密器对象，使用 CBC 模式和随机的初始化向量
    cipher = Blowfish.new(key, mode=Blowfish.MODE_CBC, iv=get_random_bytes(8))
    padded_plaintext = pad(plaintext, cipher.block_size)  # 填充明文数据
    ciphertext = cipher.encrypt(padded_plaintext)  # 加密明文

    decipher = Blowfish.new(key, mode=Blowfish.MODE_CBC, iv=cipher.iv)  # 创建 Blowfish 加密器对象
    decrypted = decipher.decrypt(ciphertext)  # 解密数据
    decrypted_data = unpad(decrypted, cipher.block_size)  # 去除填充

    #print('原始数据:', plaintext)
    #print('加密后:', ciphertext.hex())
    #print('解密后:', decrypted_data)
    return ciphertext.hex()

