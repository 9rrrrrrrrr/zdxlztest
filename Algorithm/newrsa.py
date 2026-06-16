from Crypto.PublicKey import RSA, ECC, ElGamal
from Crypto.Random import get_random_bytes
from Crypto.Cipher import PKCS1_OAEP, AES

# RSA加解密示例
def rsa_example():
    # 生成RSA密钥对
    key = RSA.generate(2048)

    # 加密
    message = b'Hello, RSA!'
    cipher_rsa = PKCS1_OAEP.new(key)
    ciphertext = cipher_rsa.encrypt(message)
    print("RSA Ciphertext:", ciphertext)

    # 解密
    decrypted_message = cipher_rsa.decrypt(ciphertext)
    print("RSA Decrypted message:", decrypted_message)


if __name__ == "__main__":
    rsa_example()
