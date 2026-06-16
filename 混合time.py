

import csv

h_duichen_algorithms_lists = ['AES-256','BLOWFISH-256','AES-256,BLOWFISH-256']
m_duichen_algorithms_lists = ['AES-192','BLOWFISH-192','AES-192,BLOWFISH-192']
l_duichen_algorithms_lists = ['AES-128', 'SM4','BLOWFISH-128','AES-128,SM4','AES-128,BLOWFISH-128','SM4,BLOWFISH-128','AES-128,SM4,BLOWFISH-128']
h_gongyao_algorithms_lists = ['RSA-15360','ECC-512','RSA-15360,ECC-512']
m_gongyao_algorithms_lists = ['RSA-7680','ECC-384','RSA-7680,ECC-384']
l_gongyao_algorithms_lists = ['RSA-3072', 'RSA-2048', 'SM2','ECC-256','RSA-3072,SM2', 'RSA-2048,SM2','RSA-3072,ECC-256', 'RSA-2048,ECC-256','ECC-256,SM2','RSA-2048,SM2,ECC-256','RSA-3072,SM2,ECC-256']
av_time = {
    'AES-256':1.34465257,
    'BLOWFISH-256':8.36845367,
    'AES-256,BLOWFISH-256':18.15479435,
    'AES-192':1.32267124,
    'BLOWFISH-192':8.35903631,
    'AES-192,BLOWFISH-192':17.82,
    'AES-128':1.31286809,
    'SM4':12.27,
    'BLOWFISH-128':8.41701144,
    'AES-128,SM4':19.1,
    'AES-128,BLOWFISH-128':17.7,
    'SM4,BLOWFISH-128':21,
    'AES-128,SM4,BLOWFISH-128':21,
    'RSA-15360':26.62279567,
    'ECC-512':17.92279567,
    'RSA-15360,ECC-512':44.54559134,
    'RSA-7680':7.1536282,
    'ECC-384':6.3136282,
    'RSA-7680,ECC-384':13.4672564,
    'RSA-3072':1.64768618,
    'RSA-2048':1.00697162,
    'SM2':2.98768618,
    'ECC-256':1.41768618,
    'RSA-3072,SM2':4.09768618,
    'RSA-2048,SM2':3.9946578,
    'RSA-3072,ECC-256':3.06537236,
    'RSA-2048,ECC-256':2.4246578,
    'ECC-256,SM2':4.40537236,
    'RSA-2048,SM2,ECC-256':5.41234398,
    'RSA-3072,SM2,ECC-256':5.51537236
}
memory_am = {
    'AES-256':46.1,
    'BLOWFISH-256':27.1,
    'AES-256,BLOWFISH-256':58.2,
    'AES-192':44.2,
    'BLOWFISH-192':25.9,
    'AES-192,BLOWFISH-192':56,
    'AES-128':42.5,
    'SM4':22.5,
    'BLOWFISH-128':24.8,
    'AES-128,SM4':48.7,
    'AES-128,BLOWFISH-128':50.9,
    'SM4,BLOWFISH-128':31.2,
    'AES-128,SM4,BLOWFISH-128':62.3,
    'RSA-15360':90.2,
    'ECC-512':121.2,
    'RSA-15360,ECC-512':145,
    'RSA-7680':86.9,
    'ECC-384':119.7,
    'RSA-7680,ECC-384':136,
    'RSA-3072':82.4,
    'RSA-2048':78.3,
    'SM2':78.6,
    'ECC-256':115.2,
    'RSA-3072,SM2':90,
    'RSA-2048,SM2':88,
    'RSA-3072,ECC-256':126,
    'RSA-2048,ECC-256':125.3,
    'ECC-256,SM2':128,
    'RSA-2048,SM2,ECC-256':138,
    'RSA-3072,SM2,ECC-256':146
}
def get_m(am):
    return memory_am[am]
def ceshi3():
    duichn_filename = './result/dc_hunhe_data.csv'
    gongyao_filename = './result/gy_hunhe_data.csv'
    columns = ["h_num", "m_num", "l_num", "h_am", "m_am", "l_am","algorithms_list", "memory","time"]
    data = []
    h_dc_num = 0.3
    m_dc_num = 0.5
    l_dc_num = 0.2
    h_gy_num = 0.2
    m_gy_num = 0.5
    l_gy_num = 0.3
    h_num = h_gy_num
    m_num = m_gy_num
    l_num = l_gy_num
    for h_algorithms in h_gongyao_algorithms_lists:
        for m_algorithms in m_gongyao_algorithms_lists:
            for l_algorithms in l_gongyao_algorithms_lists:
                h_algorithms_list = h_algorithms.split(',')
                m_algorithms_list = m_algorithms.split(',')
                l_algorithms_list = l_algorithms.split(',')
                all_ams = h_algorithms+','+m_algorithms+','+l_algorithms
                algorithms_list = h_algorithms_list + m_algorithms_list + l_algorithms_list
                #print(amslists)
                me = get_m(h_algorithms)+get_m(m_algorithms)+get_m(l_algorithms)
                am_time_list = [h_num*av_time[h_algorithms],m_num*av_time[m_algorithms],l_num*av_time[l_algorithms]]
                amtime = max(am_time_list)
                #print(algorithms_list)
                result = [h_num, m_num, l_num, h_algorithms, m_algorithms, l_algorithms,
                          all_ams,me,amtime]
                data.append(result)
    with open(gongyao_filename, 'a+', encoding='utf-8', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(columns)
        writer.writerows(data)

ceshi3()