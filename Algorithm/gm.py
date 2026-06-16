import base64
import binascii
import json
import time
from gmssl import sm2,func
from gmssl.sm4 import CryptSM4, SM4_ENCRYPT, SM4_DECRYPT
def encrypt_sm2(data):
    private_key = '00B9AB0B828FF68872F21A837FC303668428DEA11DCD1B24429D0C99E24EED83D5'
    public_key = 'B9C9A6E04E9C91F7BA880429273747D7EF5DDEB0BB2FF6317EB00BEF331A83081A6994B8993F3F5D6EADDDB81872266C87C018FB4162F5AF347B483E24620207'
    # sm2_crypt = sm2.CryptSM2(public_key=public_key, private_key=private_key)
    # 对接java 时验签失败可以使用
    data_bytes = bytes(data, encoding='utf-8')
    sm2_crypt = sm2.CryptSM2(public_key=public_key, private_key=private_key, asn1=True)
    # 数据和加密后数据为bytes类型
    enc_data = sm2_crypt.encrypt(data_bytes)
    result = str(base64.b64encode(enc_data), encoding='utf-8')
    #dec_data = sm2_crypt.decrypt(enc_data)
    return result

def encrypt_sm4(data):
    key = b'3l5butlj26hvv313'
    data_bytes = bytes(data, encoding='utf-8')
    iv = b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'  # bytes类型
    crypt_sm4 = CryptSM4(padding_mode=3)  # 默认填充为”3-PKCS7“
    crypt_sm4.set_key(key, SM4_ENCRYPT)
    encrypt_value = crypt_sm4.crypt_cbc(iv, data_bytes)  # bytes类型
    result = str(base64.b64encode(encrypt_value), encoding='utf-8')
    return result

'''
with open('D:/pythonproject/100.js','r',encoding='utf-8') as f:
    datas = str(json.load(f))
    enc_sm2 = encrypt_sm2(datas)
    enc_sm4 = encrypt_sm4(datas)
    print(enc_sm2)
    print(enc_sm4)
'''