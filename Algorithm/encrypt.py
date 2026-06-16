from Algorithm.aes import *
from Algorithm.RSA import *
from Algorithm.gm import *
import string
import random
class Encrypt:
    def __init__(self,am_list,datas):
        self.am_list = am_list
        self.datas = datas
    def keyGenerater(self,length):
        if length not in (16, 24, 32):
            return None
        x = string.ascii_letters + string.digits
        return ''.join([random.choice(x) for i in range(length)])
    def encrypt(self,algorithm, data):
        if algorithm == 'AES-192':
            key_24 = keyGenerater(24)
            dataenc = encrypt_aes(key_24, data)
            return dataenc
        elif algorithm == 'AES-256':
            key_32 = keyGenerater(32)
            dataenc = encrypt_aes(key_32, data)
            return dataenc
        elif algorithm in rsa_algorithms:
            dataenc = encrypt_rsa(algorithm, data)
            return dataenc
        elif algorithm == 'SM4':
            dataenc = encrypt_sm4(data)
            return dataenc
        elif algorithm == 'AES-128':
            key_16 = keyGenerater(16)
            dataenc = encrypt_aes(key_16, data)
            return dataenc
        elif algorithm == 'SM2':
            dataenc = encrypt_sm2(data)
            return dataenc

    def list_encrypt(am_list,datas):
        for ag in am_list:
            enc = encrypt(ag, datas)
            datas = enc