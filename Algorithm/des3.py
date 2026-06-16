from Crypto.Cipher import DES3
from Crypto.Random import get_random_bytes
from Crypto.Util.Padding import pad, unpad
def encrypt_des3(data):

    key = get_random_bytes(24)  # 生成随机的8字节密钥

    #plaintext = b'Hello, world!'  # 加密数据
    plaintext = bytes(data,encoding = 'utf-8')
    cipher = DES3.new(key, DES3.MODE_ECB)  # 创建 DES3 加密器对象
    padded_plaintext = pad(plaintext, cipher.block_size)  # 填充明文数据

    ciphertext = cipher.encrypt(padded_plaintext)  # 加密

    decrypt_cipher = DES3.new(key, DES3.MODE_ECB)  # 创建新的 DES3 加密器对象
    decrypted = decrypt_cipher.decrypt(ciphertext)  # 解密
    decrypted_data = unpad(decrypted, cipher.block_size)  # 去除填充

    #print('原始数据:', plaintext)
    #print('加密后:', ciphertext.hex())
    #print('解密后:', decrypted_data)
    return ciphertext.hex()

