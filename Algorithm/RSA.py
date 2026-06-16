""" 数据实现 RSA 加密解密;

"""

import base64
import csv
import json
import time
import functools
from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_v1_5 as PKCS1_v1_5_cipper
from Crypto.Cipher import PKCS1_v1_5
import timeit
PUBLIC_KEY_1024_PATH = 'D:/pythonproject/Algorithm/rsa_key_1024.pem'
PRIVATE_KEY_1024_PATH = 'D:/pythonproject/Algorithm/pri_key_1024.pem'
PUBLIC_KEY_2048_PATH = 'D:/pythonproject/Algorithm/rsa_key_2048.pem'
PRIVATE_KEY_2048_PATH = 'D:/pythonproject/Algorithm/pri_key_2048.pem'
PUBLIC_KEY_3072_PATH = 'D:/pythonproject/Algorithm/rsa_key_3072.pem'
PRIVATE_KEY_3072_PATH = 'D:/pythonproject/Algorithm/pri_key_3072.pem'
PUBLIC_KEY_7680_PATH = 'D:/pythonproject/Algorithm/rsa_key_7680.pem'
PRIVATE_KEY_7680_PATH = 'D:/pythonproject/Algorithm/pri_key_7680.pem'
PUBLIC_KEY_15360_PATH = 'D:/pythonproject/Algorithm/rsa_key_15360.pem'
PRIVATE_KEY_15360_PATH = 'D:/pythonproject/Algorithm/pri_key_15360.pem'
def get_key_length(algorithm):
    if algorithm == 'RSA-2048':
        pubkey = PUBLIC_KEY_2048_PATH
        prikey = PRIVATE_KEY_2048_PATH
        enclength = int(2048/8 - 11)
        declength = int(2048/8)
        return pubkey,prikey,enclength,declength
    elif algorithm == 'RSA-3072':
        pubkey = PUBLIC_KEY_3072_PATH
        prikey = PRIVATE_KEY_3072_PATH
        enclength = int(3072 / 8 - 11)
        declength = int(3072 / 8)
        return pubkey, prikey, enclength, declength
    elif algorithm == 'RSA-7680':
        pubkey = PUBLIC_KEY_7680_PATH
        prikey = PRIVATE_KEY_7680_PATH
        enclength = int(7680 / 8 - 11)
        declength = int(7680 / 8)
        return pubkey, prikey, enclength, declength
    elif algorithm == 'RSA-15360':
        pubkey = PUBLIC_KEY_15360_PATH
        prikey = PRIVATE_KEY_15360_PATH
        enclength = int(15360 / 8 - 11)
        declength = int(15360 / 8)
        return pubkey, prikey, enclength, declength
def encrypt_rsa(algorithm,data):
    pubkey, prikey, enclength, declength = get_key_length(algorithm)
    encrypt_result = b''
    public_key = RSA.importKey(open(pubkey).read())
    cipher = PKCS1_v1_5_cipper.new(public_key)
    while data:
        input_data = data[:enclength]
        #print(input_data)
        #print('\n')
        data = data[enclength:]
        out_data = cipher.encrypt(input_data.encode(encoding='utf-8'))
        encrypt_result += out_data
    # 进行数据的加密
    #print(encrypt_result)
    encrypt_result = str(base64.b64encode(encrypt_result),encoding='utf-8')
    return encrypt_result

def decrypt_rsa(algorithm,data):
    """使用私钥解密.
        :param decrypt_message: 需要解密的内容.
        解密之后的内容直接是字符串，不需要在进行转义
    """

    pubkey, prikey, enclength, declength = get_key_length(algorithm)
    rsa_key = RSA.importKey(open(prikey).read())
    decrypt_result = b""
    max_length = declength
    decrypt_message = base64.b64decode(data)
    cipher = PKCS1_v1_5_cipper.new(rsa_key)
    while decrypt_message:
        input_data = decrypt_message[:max_length]
        decrypt_message = decrypt_message[max_length:]
        out_data = cipher.decrypt(input_data, '')
        decrypt_result += out_data.decode(encoding='utf-8').encode(encoding='utf-8').strip()  # 此处不能使用 str(out_data) 直接转换bytes
    return decrypt_result.decode(encoding='utf-8')
def time(am,data):
    enc = encrypt_rsa(am,data)
    dec = decrypt_rsa(am, enc)
with open('../data/10kb.txt', 'r', encoding='utf-8') as f:
    kb_10_data = f.read()
with open('../data/20kb.txt', 'r', encoding='utf-8') as f:
    kb_20_data = f.read()
with open('../data/30kb.txt', 'r', encoding='utf-8') as f:
    kb_30_data = f.read()
with open('../data/40kb.txt', 'r', encoding='utf-8') as f:
    kb_40_data = f.read()
with open('../data/50kb.txt', 'r', encoding='utf-8') as f:
    kb_50_data = f.read()
with open('../data/60kb.txt', 'r', encoding='utf-8') as f:
    kb_60_data = f.read()
with open('../data/70kb.txt', 'r', encoding='utf-8') as f:
    kb_70_data = f.read()
with open('../data/80kb.txt', 'r', encoding='utf-8') as f:
    kb_80_data = f.read()
with open('../data/90kb.txt', 'r', encoding='utf-8') as f:
    kb_90_data = f.read()
with open('../data/100kb.txt', 'r', encoding='utf-8') as f:
    kb_100_data = f.read()

datas = [kb_10_data,kb_20_data,kb_30_data,kb_40_data,kb_50_data,kb_60_data,kb_70_data,kb_80_data,kb_90_data,kb_100_data]
ams = ['RSA-2048','RSA-3072','RSA-7680','RSA-15360']
timefile = "./time.csv"
columns = ["am_list",  "10kb", "20kb", "30kb", "40kb", "50kb","60kb","70kb","80kb","90kb","100kb"]
timedatas = []
for am in ams:
    timeam = [am]
    for data in datas:
        time(am,data)
        timer = timeit.Timer(functools.partial(time, am, data))
        execution_time = timer.timeit(number=1)
        timeam.append(execution_time)
    print(timeam)
    timedatas.append(timeam)

with open(timefile,'a+',encoding='utf-8',newline='') as f:
    writer = csv.writer(f)
    writer.writerow(columns)
    writer.writerows(timedatas)

