from Crypto.PublicKey import ElGamal
from Crypto.Cipher import PKCS1_OAEP
from Crypto import Random

# 生成ElGamal密钥对
random_gen = Random.new().read
key = ElGamal.generate(1024, random_gen)

# 获取公钥和私钥
public_key = key.publickey()
private_key = key

# 要加密的明文
plaintext = b'Hello, ElGamal!'

# 加密
cipher = PKCS1_OAEP.new(public_key)
ciphertext = cipher.encrypt(plaintext)

print("Ciphertext:", ciphertext)

# 解密
decrypt_cipher = PKCS1_OAEP.new(private_key)
decrypted_plaintext = decrypt_cipher.decrypt(ciphertext)

print("Decrypted plaintext:", decrypted_plaintext.decode())
