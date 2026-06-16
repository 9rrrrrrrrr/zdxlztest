'''
key：RSA 密钥对象（公钥或私钥）。
hashAlgo：哈希算法，用于计算散列值。可以使用 Crypto.Hash 模块中的哈希算法，例如 Crypto.Hash.SHA256。
mgfunc：掩码生成函数（Mask Generation Function），用于生成掩码以进行填充。默认为 None，表示使用标准的 MGF1。
label：可选参数，用于标识消息的标签。默认为 b''。
randfunc：可选参数，用于生成随机数。默认为 None，表示使用 Crypto.Random 模块中的默认随机数生成器。
'''
from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_OAEP
from Crypto.Hash import SHA256

key = RSA.generate(2048)  # 生成 RSA 密钥对
plaintext = b'Hello, world!'  # 加密数据

cipher = PKCS1_OAEP.new(key, hashAlgo=SHA256)  # 创建 PKCS1_OAEP 加密器对象
ciphertext = cipher.encrypt(plaintext)  # 加密

decrypt_cipher = PKCS1_OAEP.new(key, hashAlgo=SHA256)  # 创建 PKCS1_OAEP 加密器对象
decrypted = decrypt_cipher.decrypt(ciphertext)  # 解密

print('原始数据:', plaintext)
print('加密后:', ciphertext.hex())
print('解密后:', decrypted)

