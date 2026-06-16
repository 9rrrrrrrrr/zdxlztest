import hashlib
import time
import string
import random
import json
from Algorithm.aes import *
from Algorithm.RSA import *
from Algorithm.SHA import *
from Algorithm.des3 import *
from Algorithm.SM import *

#随机生成密钥
def keyGenerater(length):
    if length not in (16, 24, 32):
        return None
    x = string.ascii_letters + string.digits
    return ''.join([random.choice(x) for i in range(length)])

def encrypt(algorithm,data):
    if algorithm == 'AES-192':
        dataenc = encrypt_aes(key_24, data)
        return dataenc
    elif algorithm == 'AES-256':
        dataenc = encrypt_aes(key_32, data)
        return dataenc
    elif algorithm == 'SHA-512':
        dataenc = encryt_sha512(data)
        return dataenc
    elif algorithm == 'SHA-384':
        dataenc = encryt_sha384(data)
        return dataenc
    elif algorithm in rsa_algorithms:
        dataenc = encrypt_rsa(algorithm, data)
        return dataenc
    elif algorithm == 'SHA-256':
        dataenc = encryt_sha256(data)
        return dataenc
    elif algorithm == 'SM4':
        dataenc = encrypt_sm4(data)
        return dataenc
    elif algorithm == 'AES-128':
        dataenc = encrypt_aes(key_16,data)
        return dataenc
    elif algorithm == 'SHA-224':
        dataenc = encryt_sha224(data)
        return dataenc
    elif algorithm == '3DES':
        dataenc = encryt_sha224(data)
        return dataenc
    elif algorithm == 'SM2':
        dataenc = encrypt_sm2(data)
        return dataenc
    elif algorithm == 'SM3':
        dataenc = encrypt_sm3(data)
        return dataenc


def serial_encrypt(data,algorithms):
    #print('当前为串行加密')
    for algorithm in algorithms:
        #print(data)
        print('使用'+algorithm+'加密')
        data = str(data)
        data = encrypt(algorithm,data)
        print(data)

#并行加密
def parallel_encrypt(data):
    for i in data:
        for key, value in i.items():
            if key in high_sensitive_datas:
                serial_encrypt(value,high_algorithms)
            elif key in middle_sensitive_datas:
                serial_encrypt(value,middle_algorithms)
            elif key in low_sensitive_datas:
                serial_encrypt(value,low_algorithms)

#混合加密
def hybrid_encrypt(data):
    return None

def get_security(config):
    return None

#128
key_16 = keyGenerater(16)
#192
key_24 = keyGenerater(24)
#256
key_32 = keyGenerater(32)
rsa_algorithms = ['RSA-2048','RSA-3072','RSA-7680','RSA-15360']
config = {
    "data":{
        "high_sensitive_data" : ['name','age','id'],
        "middle_sensitive_data" : ['guid','picture','company','gender'],
        "low_sensitive_data" : ['isActive','registered','latitude']
    },
    "algorithm":{
        "high_algorithm" : ['3DES'],
        "middle_algorithm" : ['AES-128'],
        "low_algorithm" : ['SM2']
    },
    "method":['s']
}

high_sensitive_datas = config.get('data').get('high_sensitive_data')
middle_sensitive_datas = config.get('data').get('middle_sensitive_data')
low_sensitive_datas= config.get('data').get('low_sensitive_data')
high_algorithms = config.get('algorithm').get('high_algorithm')
middle_algorithms = config.get('algorithm').get('middle_algorithm')
low_algorithms = config.get('algorithm').get('low_algorithm')
method = config.get('method')[0]

def main():
    with open('./100mb.txt', 'a+', encoding='utf-8') as f:
        f.write('\n')
        f.write('串行')
        for i in high_algorithms:
            f.write(i)
        '''
        for i in middle_algorithms:
            f.write(i)
        for i in low_algorithms:
            f.write(i)
        '''
        f.write('\n')
        for num in range(10):
            with open('./data/100mb.js', 'r', encoding='utf-8') as fp:
                json_datas = json.load(fp)
                #print(json_datas)
            start_time = time.time()
            if method == 's':
                print('当前为串行加密')
                serial_encrypt(json_datas,high_algorithms)
            elif method == 'p':
                print('当前为并行加密')
                parallel_encrypt(json_datas)
            elif method == 'h':
                print('当前为混合加密')
                parallel_encrypt(json_datas)
            end_time = time.time()
            #print(json_datas)
            run_time = end_time - start_time
            #print(json_data)
            f.writelines(str(run_time))
            f.write('\n')

if __name__ == "__main__":
    main()

