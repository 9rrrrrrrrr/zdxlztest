import timeit
import functools
import string
import random
import sys
import csv
from Algorithm.aes import *
from Algorithm.RSA import *
from functools import reduce
from Algorithm.blowfish import *
from Algorithm.cast import *
from Algorithm.chacha20 import *
from Algorithm.Salsa20 import *
mb_5_filename = './data/5mb.txt'
mb_10_filename = './data/10mb.txt'
mb_15_filename = './data/15mb.txt'
mb_20_filename = './data/20mb.txt'
mb_25_filename = './data/25mb.txt'
mb_30_filename = './data/30mb.txt'
mb_35_filename = './data/35mb.txt'
mb_40_filename = './data/40mb.txt'
mb_45_filename = './data/45mb.txt'
mb_50_filename = './data/50mb.txt'
mb_55_filename = './data/55mb.txt'
mb_60_filename = './data/60mb.txt'
mb_65_filename = './data/65mb.txt'
mb_70_filename = './data/70mb.txt'
mb_75_filename = './data/75mb.txt'
mb_80_filename = './data/80mb.txt'
mb_85_filename = './data/85mb.txt'
mb_90_filename = './data/90mb.txt'
mb_95_filename = './data/95mb.txt'
mb_100_filename = './data/100mb.txt'
algorithm_my_strength={
    '3DES-3': 112,
    'AES-128': 128,
    'AES-192': 192,
    'AES-256': 256,
    'SM4': 128,
    'BLOWFISH-256': 256,
    'BLOWFISH-192': 192,
    'BLOWFISH-128': 128,
    'CHACHA20': 256,
    'SALSA20-256': 256,
    'CAST': 128,
    'SALSA20-128': 128,
    'RSA-2048': 112,
    'RSA-3072': 128,
    'RSA-7680': 192,
    'RSA-15360': 256,
    'SM2': 128
}
gm_list=['SM2','SM3','SM4']
rsa_algorithms = ['RSA-2048','RSA-3072','RSA-7680','RSA-15360']
h_duichen_algorithms_lists = ['AES-256,BLOWFISH-256','AES-256,CHACHA20','AES-256,SALSA20-256','BLOWFISH-256,CHACHA20','BLOWFISH-256,SALSA20-256','CHACHA20,SALSA20-256','AES-256,BLOWFISH-256,CHACHA20','AES-256,CHACHA20,SALSA20-256','BLOWFISH-256,CHACHA20,SALSA20-256','AES-256,BLOWFISH-256,CHACHA20,SALSA20-256']
m_duichen_algorithms_lists = ['AES-192,BLOWFISH-192']
l_duichen_algorithms_lists = ['AES-128', 'SM4', 'AES-128,AES-128', 'AES-128,SM4', 'SM4,AES-128', 'SM4,SM4', 'AES-128,AES-128,AES-128', 'AES-128,AES-128,SM4', 'AES-128,SM4,AES-128', 'AES-128,SM4,SM4', 'SM4,AES-128,AES-128', 'SM4,AES-128,SM4', 'SM4,SM4,AES-128', 'SM4,SM4,SM4']
l_duichen_algorithms_with_not_gm_lists = ['AES-128,BLOWFISH-128','AES-128,CAST','AES-128,SALSA20-128','BLOWFISH-128,CAST','BLOWFISH-128,SALSA20-128','CAST,SALSA20-128','AES-128,BLOWFISH-128,CAST','AES-128,CAST,SALSA20-128','BLOWFISH-128,CAST,SALSA20-128','AES-128,BLOWFISH-128,CAST,SALSA20-128']
h_gongyao_algorithms_lists = ['RSA-15360','RSA-15360,RSA-15360','RSA-15360,RSA-15360,RSA-15360']
m_gongyao_algorithms_lists = ['RSA-7680','RSA-7680,RSA-7680','RSA-7680,RSA-7680,RSA-7680']
l_gongyao_algorithms_lists = ['RSA-3072', 'RSA-2048', 'SM2', 'RSA-3072,RSA-3072', 'RSA-3072,RSA-2048', 'RSA-3072,SM2', 'RSA-2048,RSA-3072', 'RSA-2048,RSA-2048', 'RSA-2048,SM2', 'SM2,RSA-3072', 'SM2,RSA-2048', 'SM2,SM2', 'RSA-3072,RSA-3072,RSA-3072', 'RSA-3072,RSA-3072,RSA-2048', 'RSA-3072,RSA-3072,SM2', 'RSA-3072,RSA-2048,RSA-3072', 'RSA-3072,RSA-2048,RSA-2048', 'RSA-3072,RSA-2048,SM2', 'RSA-3072,SM2,RSA-3072', 'RSA-3072,SM2,RSA-2048', 'RSA-3072,SM2,SM2', 'RSA-2048,RSA-3072,RSA-3072', 'RSA-2048,RSA-3072,RSA-2048', 'RSA-2048,RSA-3072,SM2', 'RSA-2048,RSA-2048,RSA-3072', 'RSA-2048,RSA-2048,RSA-2048', 'RSA-2048,RSA-2048,SM2', 'RSA-2048,SM2,RSA-3072', 'RSA-2048,SM2,RSA-2048', 'RSA-2048,SM2,SM2', 'SM2,RSA-3072,RSA-3072', 'SM2,RSA-3072,RSA-2048', 'SM2,RSA-3072,SM2', 'SM2,RSA-2048,RSA-3072', 'SM2,RSA-2048,RSA-2048', 'SM2,RSA-2048,SM2', 'SM2,SM2,RSA-3072', 'SM2,SM2,RSA-2048', 'SM2,SM2,SM2']
l_gongyao_algorithms_with_not_gm_lists = ['RSA-3072', 'RSA-2048', 'RSA-3072,RSA-3072', 'RSA-3072,RSA-2048', 'RSA-2048,RSA-3072', 'RSA-2048,RSA-2048', 'RSA-3072,RSA-3072,RSA-3072', 'RSA-3072,RSA-3072,RSA-2048', 'RSA-3072,RSA-2048,RSA-3072', 'RSA-3072,RSA-2048,RSA-2048', 'RSA-2048,RSA-3072,RSA-3072', 'RSA-2048,RSA-3072,RSA-2048', 'RSA-2048,RSA-2048,RSA-3072', 'RSA-2048,RSA-2048,RSA-2048']


def get_filename(num):
    data_filename = ""
    if num == 0.05:
        data_filename = mb_5_filename
    elif num == 0.1:
        data_filename = mb_10_filename
    elif num == 0.15:
        data_filename = mb_15_filename
    elif num == 0.2:
        data_filename =mb_20_filename
    elif num == 0.25:
        data_filename = mb_25_filename
    elif num == 0.3:
        data_filename = mb_30_filename
    elif num == 0.35:
        data_filename = mb_35_filename
    elif num == 0.4:
        data_filename = mb_40_filename
    elif num == 0.45:
        data_filename = mb_45_filename
    elif num == 0.5:
        data_filename = mb_50_filename
    elif num == 0.55:
        data_filename = mb_55_filename
    elif num == 0.6:
        data_filename = mb_60_filename
    elif num == 0.65:
        data_filename = mb_65_filename
    elif num == 0.7:
        data_filename = mb_70_filename
    elif num == 0.75:
        data_filename = mb_75_filename
    elif num == 0.8:
        data_filename = mb_80_filename
    elif num == 0.85:
        data_filename = mb_85_filename
    elif num == 0.9:
        data_filename = mb_90_filename
    elif num == 0.95:
        data_filename = mb_95_filename
    elif num == 1:
        data_filename = mb_100_filename
    return data_filename

def strength(algorithms):
    num = []
    for algorithm in algorithms:
        num.append(algorithm_my_strength[algorithm])
    #print(num)
    if (max(num)-min(num) >= 32):
        strength = max(num)
    else:
        strength = sum(num)/len(num)
    return strength
def all_strength(a,b,c,h_algorithms,m_algorithms,l_algorithms):
    all_am_strength = a * h_algorithms + b * m_algorithms + c * l_algorithms
    return all_am_strength


def miping_security(algorithms_list):
    for algorithm in algorithms_list:
        if algorithm in gm_list:
            return 0.5
    return 0.25

def all_security(mp_security,all_strength):
    all_am_security = mp_security*(all_strength/256)
    return str(all_am_security)

def keyGenerater(length):
    if length not in (16, 24, 32):
        return None
    x = string.ascii_letters + string.digits
    return ''.join([random.choice(x) for i in range(length)])
def encrypt(algorithm,data):
    if algorithm == 'AES-192':
        #key_24 = keyGenerater(24)
        dataenc = encrypt_aes(24, data)
        return dataenc
    elif algorithm == 'AES-256':
        #key_32 = keyGenerater(32)
        dataenc = encrypt_aes(32, data)
        return dataenc
    elif algorithm in rsa_algorithms:
        dataenc = encrypt_rsa(algorithm, data)
        return dataenc
    elif algorithm == 'SM4':
        dataenc = encrypt_sm4(data)
        return dataenc
    elif algorithm == 'AES-128':
        #key_16 = keyGenerater(16)
        dataenc = encrypt_aes(16,data)
        return dataenc
    elif algorithm == 'SM2':
        dataenc = encrypt_sm2(data)
        return dataenc
    elif algorithm == 'BLOWFISH-256':
        dataenc = encrypt_blowfish(32,data)
        return dataenc
    elif algorithm == 'BLOWFISH-192':
        dataenc = encrypt_blowfish(24,data)
        return dataenc
    elif algorithm == 'BLOWFISH-128':
        dataenc = encrypt_blowfish(16,data)
        return dataenc
    elif algorithm == 'CHACHA20':
        dataenc = encrypt_chacha20(data)
        return dataenc
    elif algorithm == 'CAST':
        dataenc = encrypt_cast(data)
        return dataenc
    elif algorithm == 'SALSA20-256':
        dataenc = encrypt_salsa20(16,data)
        return dataenc
    elif algorithm == 'SALSA20-128':
        dataenc = encrypt_salsa20(32,data)
        return dataenc

def list_encrypt(list,data):
    for ag in list:
        #print(ag)
        enc = encrypt(ag,data)
        #print(enc)
        data = enc
def get_p(am_list):
    security = []
    for am in am_list:
        am_security = miping_security(am) * (algorithm_my_strength[am] / 256)
        security.append(1 - am_security)
    product = reduce(lambda x, y: x * y, security)
    #security_all_am = 1 - product
    return product
def get_security(h_num,m_num,l_num,h_p,m_p,l_p):
    sys_p = h_num*h_p+m_num*m_p+l_num*l_p
    sys_s = 1-sys_p
    return sys_s
'''
def get_all_am_security(ams_list):
    for am_plan in ams_list:
        plan = am_plan.split(',')
        mp = miping_security(plan)
        am_strength = strength(plan)
        am_security = all_security(mp,am_strength)
        return am_security
'''
def ceshi1():
    num_list = [0,0.05,0.1,0.15,0.2,0.25,0.3,0.35,0.4,0.45,0.5,0.55,0.6,0.65,0.7,0.75,0.8,0.85,0.9,0.95,1]
    filename = './result/duichen_hunhe_canshu_s_data.csv'
    columns = ["h_num", "m_num", "l_num", "h_am", "m_am", "l_am", "am_lists","security"]
    data = []
    h_hunhe_lists = ['AES-256,CHACHA20']
    m_hunhe_lists = ['AES-192,BLOWFISH-192']
    l_hunhe_lists = ['AES-128,SALSA20-128']
    for h_algorithms in h_hunhe_lists:
        for m_algorithms in m_hunhe_lists:
            for l_algorithms in l_hunhe_lists:
                ams = h_algorithms+'/'+m_algorithms+'/'+l_algorithms
                h_algorithms_list = h_algorithms.split(',')
                m_algorithms_list = m_algorithms.split(',')
                l_algorithms_list = l_algorithms.split(',')
                algorithms_list = h_algorithms_list+ m_algorithms_list + l_algorithms_list
                h_p = get_p(h_algorithms_list)
                m_p = get_p(m_algorithms_list)
                l_p = get_p(l_algorithms_list)
                for h_num in num_list:
                    for m_num in num_list:
                        if (h_num + m_num)<=1:
                            l_num = 1-h_num-m_num
                            l_num = round(l_num,2)
                            all_algorithm_security = get_security(h_num, m_num, l_num, h_p, m_p, l_p)
                            result = [h_num, m_num, l_num, h_algorithms[0], m_algorithms[0], l_algorithms[0],
                                      ams,all_algorithm_security]
                            data.append(result)
    with open(filename, 'a+', encoding='utf-8', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(columns)
        writer.writerows(data)
def main():
    num_list = [0,0.05,0.1,0.15,0.2,0.25,0.3,0.35,0.4,0.45,0.5,0.55,0.6,0.65,0.7,0.75,0.8,0.85,0.9,0.95,1]
    filename = './result/duichen_hunhe_canshu_data.csv'
    columns = ["h_num", "m_num", "l_num", "h_am", "m_am", "l_am", "am_lists","security", "time"]
    data = []
    h_hunhe_lists = ['AES-256,CHACHA20']
    m_hunhe_lists = ['AES-192,BLOWFISH-192']
    l_hunhe_lists = ['AES-128,SALSA20-128']
    for h_algorithms in h_hunhe_lists:
        for m_algorithms in m_hunhe_lists:
            for l_algorithms in l_hunhe_lists:
                ams = h_algorithms+'/'+m_algorithms+'/'+l_algorithms
                h_algorithms_list = h_algorithms.split(',')
                m_algorithms_list = m_algorithms.split(',')
                l_algorithms_list = l_algorithms.split(',')
                algorithms_list = h_algorithms_list+ m_algorithms_list + l_algorithms_list
                h_all_strength = strength(h_algorithms_list)
                m_all_strength = strength(m_algorithms_list)
                l_all_strength = strength(l_algorithms_list)
                mp_se = miping_security(algorithms_list)
                for h_num in num_list:
                    for m_num in num_list:
                        if (h_num + m_num)<=1:
                            l_num = 1-h_num-m_num
                            l_num = round(l_num,2)
                            all_algorithm_strength = all_strength(h_num,m_num,l_num,h_all_strength,m_all_strength,l_all_strength)
                            all_algorithm_security = all_security(mp_se,all_algorithm_strength)
                            #print(h_num,m_num,l_num)
                            h_file_name = get_filename(h_num)
                            #print(h_file_name)
                            m_file_name = get_filename(m_num)
                            l_file_name = get_filename(l_num)
                            if h_file_name != "":
                                with open(h_file_name, 'r', encoding='utf-8') as f:
                                    h_data = f.read()
                            if m_file_name != "":
                                with open(m_file_name, 'r', encoding='utf-8') as f:
                                    m_data = f.read()
                            if l_file_name != "":
                                with open(l_file_name, 'r', encoding='utf-8') as f:
                                    l_data = f.read()
                            if h_file_name!="":
                                list_encrypt(h_algorithms_list,h_data)
                                timer = timeit.Timer(functools.partial(list_encrypt,h_algorithms_list, h_data))
                                h_execution_time = timer.timeit(number=10)
                            else:
                                h_execution_time = 0
                            if m_file_name!="":
                                list_encrypt(m_algorithms_list, m_data)
                                timer = timeit.Timer(functools.partial(list_encrypt, m_algorithms_list, m_data))
                                m_execution_time = timer.timeit(number=10)
                            else:
                                m_execution_time = 0
                            if l_file_name!="":
                                #print(l_algorithms)
                                list_encrypt(l_algorithms_list, l_data)
                                timer = timeit.Timer(functools.partial(list_encrypt, l_algorithms_list, l_data))
                                l_execution_time = timer.timeit(number=10)
                            else:
                                l_execution_time = 0
                            execution_time = h_execution_time+m_execution_time+l_execution_time
                            result = [h_num,m_num,l_num,h_algorithms,m_algorithms,l_algorithms,ams,all_algorithm_security,execution_time]
                            print(result)
                            data.append(result)
    with open(filename,'a+',encoding='utf-8',newline='') as f:
        writer = csv.writer(f)
        writer.writerow(columns)
        writer.writerows(data)

def ceshi():
    filename = './result/duichen_hunhe_am_data.csv'
    columns = ["h_num", "m_num", "l_num", "h_am", "m_am", "l_am", "algorithms_list", "security", "time"]
    data = []
    h_num = 0.2
    m_num = 0.5
    l_num = 0.3
    for h_algorithms in h_duichen_algorithms_lists:
        for m_algorithms in m_duichen_algorithms_lists:
            for l_algorithms in l_duichen_algorithms_with_not_gm_lists:
                h_algorithms_list = h_algorithms.split(',')
                m_algorithms_list = m_algorithms.split(',')
                l_algorithms_list = l_algorithms.split(',')
                all_ams = h_algorithms + '-' + m_algorithms + '-' + l_algorithms
                algorithms_list = h_algorithms_list + m_algorithms_list + l_algorithms_list
                # print(algorithms_list)
                h_all_strength = strength(h_algorithms_list)
                m_all_strength = strength(m_algorithms_list)
                l_all_strength = strength(l_algorithms_list)
                mp_se = miping_security(algorithms_list)
                all_algorithm_strength = all_strength(h_num, m_num, l_num, h_all_strength, m_all_strength,
                                                      l_all_strength)
                all_algorithm_security = all_security(mp_se, all_algorithm_strength)
                # print(h_num,m_num,l_num)
                h_file_name = get_filename(h_num)
                # print(h_file_name)
                m_file_name = get_filename(m_num)
                l_file_name = get_filename(l_num)
                if h_file_name != "":
                    with open(h_file_name, 'r', encoding='utf-8') as f:
                        h_data = f.read()
                if m_file_name != "":
                    with open(m_file_name, 'r', encoding='utf-8') as f:
                        m_data = f.read()
                if l_file_name != "":
                    with open(l_file_name, 'r', encoding='utf-8') as f:
                        l_data = f.read()
                if h_file_name != "":
                    list_encrypt(h_algorithms_list, h_data)
                    timer = timeit.Timer(functools.partial(list_encrypt, h_algorithms_list, h_data))
                    h_execution_time = timer.timeit(number=10)
                else:
                    h_execution_time = 0
                if m_file_name != "":
                    list_encrypt(m_algorithms_list, m_data)
                    timer = timeit.Timer(functools.partial(list_encrypt, m_algorithms_list, m_data))
                    m_execution_time = timer.timeit(number=10)
                else:
                    m_execution_time = 0
                if l_file_name != "":
                    # print(l_algorithms)
                    list_encrypt(l_algorithms_list, l_data)
                    timer = timeit.Timer(functools.partial(list_encrypt, l_algorithms_list, l_data))
                    l_execution_time = timer.timeit(number=10)
                else:
                    l_execution_time = 0
                execution_time = h_execution_time + m_execution_time + l_execution_time
                result = [h_num, m_num, l_num, h_algorithms, m_algorithms, l_algorithms,
                          all_ams, all_algorithm_security, execution_time]
                print(result)
                data.append(result)
    with open(filename, 'a+', encoding='utf-8', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(columns)
        writer.writerows(data)
def ceshi2():
    filename = './result/duichen_hunhe_ams_data.csv'
    columns = ["h_num", "m_num", "l_num", "h_am", "m_am", "l_am", "algorithms_list", "security"]
    data = []
    h_num = 0.2
    m_num = 0.5
    l_num = 0.3
    for h_algorithms in h_duichen_algorithms_lists:
        for m_algorithms in m_duichen_algorithms_lists:
            for l_algorithms in l_duichen_algorithms_with_not_gm_lists:
                h_algorithms_list = h_algorithms.split(',')
                m_algorithms_list = m_algorithms.split(',')
                l_algorithms_list = l_algorithms.split(',')
                all_ams = h_algorithms + '/' + m_algorithms + '/' + l_algorithms
                algorithms_list = h_algorithms_list + m_algorithms_list + l_algorithms_list
                # print(algorithms_list)
                h_p = get_p(h_algorithms_list)
                m_p = get_p(m_algorithms_list)
                l_p = get_p(l_algorithms_list)

                all_algorithm_security = get_security(h_num, m_num, l_num, h_p, m_p, l_p)
                result = [h_num, m_num, l_num, h_algorithms, m_algorithms, l_algorithms,
                          all_ams, all_algorithm_security]
                data.append(result)
    with open(filename, 'a+', encoding='utf-8', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(columns)
        writer.writerows(data)

ceshi2()
#ceshi(duchen_list)

#if __name__ == "__main__":
   # main()
