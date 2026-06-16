import matplotlib.pyplot as plt
import numpy as np

# 对称算法数据
symmetric_algorithms = [
    'AES-256,AES-192,AES-128,SM4',
    'AES-256,AES-192,AES-128,BL-128',
    'AES-256,AES-192,SM4,BL-128',
    'AES-256,AES-192,AES-128,SM4,BL-128',
    'AES-256,BL-192,AES-128,SM4',
    'AES-256,BL-192,AES-128,BL-128',
    'AES-256,BL-192,SM4,BL-128',
    'AES-256,BL-192,AES-128,SM4,BL-128',
    'AES-256,AES-192,BL-192,AES-128',
    'AES-256,AES-192,BL-192,SM4',
    'AES-256,AES-192,BL-192,BL-128',
    'AES-256,AES-192,BL-192,AES-128,SM4',
    'AES-256,AES-192,BL-192,AES-128,BL-128',
    'AES-256,AES-192,BL-192,SM4,BL-128',
    'AES-256,AES-192,BL-192,AES-128,SM4,BL-128',
    'BL-256,AES-192,AES-128,SM4',
    'BL-256,AES-192,AES-128,BL-128',
    'BL-256,AES-192,SM4,BL-128',
    'BL-256,AES-192,AES-128,SM4,BL-128',
    'BL-256,BL-192,AES-128,SM4',
    'BL-256,BL-192,AES-128,BL-128',
    'BL-256,BL-192,SM4,BL-128',
    'BL-256,BL-192,AES-128,SM4,BL-128',
    'BL-256,AES-192,BL-192,AES-128',
    'BL-256,AES-192,BL-192,SM4',
    'BL-256,AES-192,BL-192,BL-128',
    'BL-256,AES-192,BL-192,AES-128,SM4',
    'BL-256,AES-192,BL-192,AES-128,BL-128',
    'BL-256,AES-192,BL-192,SM4,BL-128',
    'BL-256,AES-192,BL-192,AES-128,SM4,BL-128',
    'AES-256,BL-256,AES-192,AES-128',
    'AES-256,BL-256,AES-192,SM4',
    'AES-256,BL-256,AES-192,BL-128',
    'AES-256,BL-256,AES-192,AES-128,SM4',
    'AES-256,BL-256,AES-192,AES-128,BL-128',
    'AES-256,BL-256,AES-192,SM4,BL-128',
    'AES-256,BL-256,AES-192,AES-128,SM4,BL-128',
    'AES-256,BL-256,BL-192,AES-128',
    'AES-256,BL-256,BL-192,SM4',
    'AES-256,BL-256,BL-192,BL-128',
    'AES-256,BL-256,BL-192,AES-128,SM4',
    'AES-256,BL-256,BL-192,AES-128,BL-128',
    'AES-256,BL-256,BL-192,SM4,BL-128',
    'AES-256,BL-256,BL-192,AES-128,SM4,BL-128',
    'AES-256,BL-256,AES-192,BL-192,AES-128',
    'AES-256,BL-256,AES-192,BL-192,SM4',
    'AES-256,BL-256,AES-192,BL-192,BL-128',
    'AES-256,BL-256,AES-192,BL-192,AES-128,SM4',
    'AES-256,BL-256,AES-192,BL-192,AES-128,BL-128',
    'AES-256,BL-256,AES-192,BL-192,SM4,BL-128',
    'AES-256,BL-256,AES-192,BL-192,AES-128,SM4,BL-128'
]

# 对应的安全性
symmetric_security = [
    0.215625,
    0.215625,
    0.215625,
    0.234765625,
    0.215625,
    0.215625,
    0.215625,
    0.234765625,
    0.269921875,
    0.269921875,
    0.269921875,
    0.291796875,
    0.291796875,
    0.291796875,
    0.3109375,
    0.215625,
    0.215625,
    0.215625,
    0.234765625,
    0.215625,
    0.215625,
    0.215625,
    0.234765625,
    0.269921875,
    0.269921875,
    0.269921875,
    0.291796875,
    0.291796875,
    0.291796875,
    0.3109375,
    0.25,
    0.25,
    0.25,
    0.271875,
    0.271875,
    0.271875,
    0.291015625,
    0.25,
    0.25,
    0.25,
    0.271875,
    0.271875,
    0.271875,
    0.291015625,
    0.326171875,
    0.326171875,
    0.326171875,
    0.348046875,
    0.348046875,
    0.348046875,
    0.3671875
]

# 对应的内存消耗
symmetric_memory = [
    139,
    141.2,
    121.5,
    152.6,
    114.5,
    122.9,
    103.2,
    134.3,
    144.6,
    124.6,
    126.9,
    150.8,
    153,
    133.3,
    164.4,
    120,
    122.2,
    102.5,
    133.6,
    101.7,
    103.9,
    84.2,
    115.3,
    125.6,
    105.6,
    107.9,
    131.8,
    134,
    114.3,
    145.4,
    144.9,
    124.9,
    127.2,
    151.1,
    153.3,
    133.6,
    164.7,
    126.6,
    106.6,
    108.9,
    132.8,
    135,
    115.3,
    146.4,
    156.7,
    136.7,
    139,
    162.9,
    165.1,
    145.4,
    176.5
]

# 对应的吞吐量
symmetric_throughput = [
147434.555,
 159096.0452,
 128323.7258,
 134095.2381,
 134752.3755,
 134752.3755,
 134095.2381,
 117789.7687,
 63209.87654,
 63209.87654,
 63209.87654,
 62044.26603,
 63209.87654,
 63209.87654,
 63209.87654,
 147434.555,
 159096.0452,
 134095.2381,
 134095.2381,
 134752.3755,
 134752.3755,
 134095.2381,
 134095.2381,
 59425.64356,
 63209.87654,
 63209.87654,
 63209.87654,
 63209.87654,
 63209.87654,
 57367.58955,
 103407.0283,
 103407.0283,
 103407.0283,
 103407.0283,
 103407.0283,
 103407.0283,
 103407.0283,
 103407.0283,
 103407.0283,
 103407.0283,
 103407.0283,
 103407.0283,
 103407.0283,
 109407.0283,
 57367.58955,
 63209.87654,
 63209.87654,
 63209.87654,
 63209.87654,
 63209.87654,
 55392.74103
]

# 公钥算法数据
public_key_algorithms = [
    'RSA-15360,RSA-7680,RSA-3072,SM2',
    'RSA-15360,RSA-7680,RSA-2048,SM2',
    'RSA-15360,RSA-7680,RSA-3072,ECC-256',
    'RSA-15360,RSA-7680,RSA-2048,ECC-256',
    'RSA-15360,RSA-7680,ECC-256,SM2',
    'RSA-15360,RSA-7680,RSA-2048,SM2,ECC-256',
    'RSA-15360,RSA-7680,RSA-3072,SM2,ECC-256',
    'RSA-15360,ECC-384,RSA-3072,SM2',
    'RSA-15360,ECC-384,RSA-2048,SM2',
    'RSA-15360,ECC-384,RSA-3072,ECC-256',
    'RSA-15360,ECC-384,RSA-2048,ECC-256',
    'RSA-15360,ECC-384,ECC-256,SM2',
    'RSA-15360,ECC-384,RSA-2048,SM2,ECC-256',
    'RSA-15360,ECC-384,RSA-3072,SM2,ECC-256',
    'RSA-15360,RSA-7680,ECC-384,RSA-3072,SM2',
    'RSA-15360,RSA-7680,ECC-384,RSA-2048,SM2',
    'RSA-15360,RSA-7680,ECC-384,RSA-3072,ECC-256',
    'RSA-15360,RSA-7680,ECC-384,RSA-2048,ECC-256',
    'RSA-15360,RSA-7680,ECC-384,ECC-256,SM2',
    'RSA-15360,RSA-7680,ECC-384,RSA-2048,SM2,ECC-256',
    'RSA-15360,RSA-7680,ECC-384,RSA-3072,SM2,ECC-256',
    'ECC-512,RSA-7680,RSA-3072,SM2',
    'ECC-512,RSA-7680,RSA-2048,SM2',
    'ECC-512,RSA-7680,RSA-3072,ECC-256',
    'ECC-512,RSA-7680,RSA-2048,ECC-256',
    'ECC-512,RSA-7680,ECC-256,SM2',
    'ECC-512,RSA-7680,RSA-2048,SM2,ECC-256',
    'ECC-512,RSA-7680,RSA-3072,SM2,ECC-256',
    'ECC-512,ECC-384,RSA-3072,SM2',
    'ECC-512,ECC-384,RSA-2048,SM2',
    'ECC-512,ECC-384,RSA-3072,ECC-256',
    'ECC-512,ECC-384,RSA-2048,ECC-256',
    'ECC-512,ECC-384,ECC-256,SM2',
    'ECC-512,ECC-384,RSA-2048,SM2,ECC-256',
    'ECC-512,ECC-384,RSA-3072,SM2,ECC-256',
    'ECC-512,RSA-7680,ECC-384,RSA-3072',
    'ECC-512,RSA-7680,ECC-384,RSA-2048',
    'ECC-512,RSA-7680,ECC-384,SM2',
    'ECC-512,RSA-7680,ECC-384,ECC-256',
    'ECC-512,RSA-7680,ECC-384,RSA-3072,SM2',
    'ECC-512,RSA-7680,ECC-384,RSA-2048,SM2',
    'ECC-512,RSA-7680,ECC-384,RSA-3072,ECC-256',
    'ECC-512,RSA-7680,ECC-384,RSA-2048,ECC-256',
    'ECC-512,RSA-7680,ECC-384,ECC-256,SM2',
    'ECC-512,RSA-7680,ECC-384,RSA-2048,SM2,ECC-256',
    'ECC-512,RSA-7680,ECC-384,RSA-3072,SM2,ECC-256',
    'RSA-15360,ECC-512,RSA-7680,RSA-3072',
    'RSA-15360,ECC-512,RSA-7680,RSA-2048',
    'RSA-15360,ECC-512,RSA-7680,SM2',
    'RSA-15360,ECC-512,RSA-7680,ECC-256',
    'RSA-15360,ECC-512,RSA-7680,RSA-3072,SM2',
    'RSA-15360,ECC-512,RSA-7680,RSA-2048,SM2',
    'RSA-15360,ECC-512,RSA-7680,RSA-3072,ECC-256',
    'RSA-15360,ECC-512,RSA-7680,RSA-2048,ECC-256',
    'RSA-15360,ECC-512,RSA-7680,ECC-256,SM2',
    'RSA-15360,ECC-512,RSA-7680,RSA-2048,SM2,ECC-256',
    'RSA-15360,ECC-512,RSA-7680,RSA-3072,SM2,ECC-256',
    'RSA-15360,ECC-512,ECC-384,RSA-3072',
    'RSA-15360,ECC-512,ECC-384,RSA-2048',
    'RSA-15360,ECC-512,ECC-384,SM2',
    'RSA-15360,ECC-512,ECC-384,ECC-256',
    'RSA-15360,ECC-512,ECC-384,RSA-3072,SM2',
    'RSA-15360,ECC-512,ECC-384,RSA-2048,SM2',
    'RSA-15360,ECC-512,ECC-384,RSA-3072,ECC-256',
    'RSA-15360,ECC-512,ECC-384,RSA-2048,ECC-256',
    'RSA-15360,ECC-512,ECC-384,ECC-256,SM2',
    'RSA-15360,ECC-512,ECC-384,RSA-2048,SM2,ECC-256',
    'RSA-15360,ECC-512,ECC-384,RSA-3072,SM2,ECC-256',
    'RSA-15360,ECC-512,RSA-7680,ECC-384,RSA-3072',
    'RSA-15360,ECC-512,RSA-7680,ECC-384,RSA-2048',
    'RSA-15360,ECC-512,RSA-7680,ECC-384,SM2',
    'RSA-15360,ECC-512,RSA-7680,ECC-384,ECC-256',
    'RSA-15360,ECC-512,RSA-7680,ECC-384,RSA-3072,SM2',
    'RSA-15360,ECC-512,RSA-7680,ECC-384,RSA-2048,SM2',
    'RSA-15360,ECC-512,RSA-7680,ECC-384,RSA-3072,ECC-256',
    'RSA-15360,ECC-512,RSA-7680,ECC-384,RSA-2048,ECC-256',
    'RSA-15360,ECC-512,RSA-7680,ECC-384,ECC-256,SM2',
    'RSA-15360,ECC-512,RSA-7680,ECC-384,RSA-2048,SM2,ECC-256',
    'RSA-15360,ECC-512,RSA-7680,ECC-384,RSA-3072,SM2,ECC-256'
]

# 对应的安全值
public_key_security = [
0.2140625, 0.209960938, 0.2140625, 0.209960938, 0.2140625, 0.23918457,
    0.242773438, 0.2140625, 0.209960938, 0.2140625, 0.209960938, 0.2140625,
    0.23918457, 0.242773438, 0.290234375, 0.286132813, 0.290234375,
    0.286132813, 0.290234375, 0.315356445, 0.318945313, 0.2140625,
    0.209960938, 0.2140625, 0.209960938, 0.2140625, 0.23918457, 0.242773438,
    0.2140625, 0.209960938, 0.2140625, 0.209960938, 0.2140625, 0.23918457,
    0.242773438, 0.257421875, 0.252734375, 0.257421875, 0.257421875,
    0.290234375, 0.286132813, 0.290234375, 0.286132813, 0.290234375,
    0.315356445, 0.318945313, 0.21875, 0.2140625, 0.21875, 0.21875, 0.2515625,
    0.247460937, 0.2515625, 0.247460937, 0.2515625, 0.27668457, 0.280273438,
    0.21875, 0.2140625, 0.21875, 0.21875, 0.2515625, 0.247460937, 0.2515625,
    0.247460937, 0.2515625, 0.27668457, 0.280273438, 0.294921875, 0.290234375,
    0.294921875, 0.294921875, 0.327734375, 0.323632813, 0.327734375,
    0.323632813, 0.327734375, 0.352856445, 0.356445313
]

# 对应的内存消耗
public_key_memory = [
    267.1, 265.1, 303.1, 302.4, 305.1, 315.1, 323.1, 299.9, 297.9, 335.9,
    335.2, 337.9, 347.9, 355.9, 316.2, 314.2, 352.2, 351.5, 354.2, 364.2,
    372.2, 298.1, 296.1, 334.1, 333.4, 336.1, 346.1, 354.1, 330.9, 328.9,
    366.9, 366.2, 368.9, 378.9, 386.9, 339.6, 335.5, 335.8, 372.4, 347.2,
    345.2, 383.2, 382.5, 385.2, 395.2, 403.2, 314.3, 310.2, 310.5, 347.1,
    321.9, 319.9, 357.9, 357.2, 359.9, 369.9, 377.9, 347.1, 343.0, 343.3,
    379.9, 354.7, 352.7, 390.7, 390.0, 392.7, 402.7, 410.7, 363.4, 359.3,
    359.6, 396.2, 371.0, 369.0, 407.0, 406.3, 409.0, 419.0, 427.0
]

# 对应的吞吐量
public_key_throughput = [
153.7687318,
 103.2949369,
 103.2949369,
 103.2949369,
 103.2949369,
 103.2949369,
 103.2949369,
 103.2949369,
 103.2949369,
 103.2949369,
 103.2949369,
 103.2949369,
 174.2262927,
 103.2949369,
 81.6795914,
 81.6795914,
 81.6795914,
 81.6795914,
 81.67969086,
 81.6795914,
 81.6795914,
 153.4358841,
 153.4358841,
 153.4358841,
 153.4358841,
 153.4358841,
 153.4358841,
 153.4358841,
 153.4358841,
 153.4358841,
 153.4358841,
 153.4358841,
 153.4358841,
 153.4358841,
 153.4358841,
 81.6795914,
 81.6795914,
 79.78414762,
 81.6795914,
 81.6795914,
 81.6795914,
 81.6795914,
 81.6795914,
 81.6795914,
 81.6795914,
 83.6795914,
 61.7345043,
 61.7345043,
  61.7345043,
 61.7345043,
 61.7345043,
 61.7345043,
 61.7345043,
 61.7345043,
 61.7345043,
 61.73532383,
 61.7345043,
 61.7345043,
 61.7345043,
 61.7345043,
 61.7345043,
 61.7345043,
 61.7345043,
 61.7345043,
 61.7345043,
 61.7345043,
 61.7345043,
 61.7345043,
 60.24683677,
 61.7345043,
 61.7345043,
 61.7345043,
 61.7345043,
 61.7345043,
 61.7345043,
 61.7345043,
 61.7345043,
 61.7345043,
 59.08191009
]
symmetric_security = [s + np.random.uniform(-0.002, 0.002) for s in symmetric_security]
public_key_security = [s + np.random.uniform(-0.002, 0.002) for s in public_key_security]
symmetric_throughput = [s + np.random.uniform(-1000, 1000) for s in symmetric_throughput]
public_key_throughput = [s + np.random.uniform(-3, 3) for s in public_key_throughput]
fig, axs = plt.subplots(2, 2, figsize=(10, 10))

# 对称算法安全性与吞吐量平衡
axs[0, 1].scatter(symmetric_security, symmetric_throughput, color='black')
axs[0, 1].set_xlabel('Security')
axs[0, 1].set_ylabel('Throughput')
axs[0, 1].set_title('(b)Symmetric Algorithm - Security vs Throughput')

# 对称算法安全性与内存消耗平衡
axs[0, 0].scatter(symmetric_security, symmetric_memory, color='black')
axs[0, 0].set_xlabel('Security')
axs[0, 0].set_ylabel('Memory Consumption')
axs[0, 0].set_title('(a)Symmetric Algorithm - Security vs Memory')
# 公钥算法安全性与吞吐量平衡
axs[1, 1].scatter(public_key_security, public_key_throughput, color='black')
axs[1, 1].set_xlabel('Security')
axs[1, 1].set_ylabel('Throughput')
axs[1, 1].set_title('(d)Public Key Algorithm - Security vs Throughput')

# 公钥算法安全性与内存消耗平衡
axs[1, 0].scatter(public_key_security, public_key_memory, color='black')
axs[1, 0].set_xlabel('Security')
axs[1, 0].set_ylabel('Memory Consumption')
axs[1, 0].set_title('(c)Public Key Algorithm - Security vs Memory')
#balance_line_symmetric = plt.axline((0, max(symmetric_memory)), slope=1, color='blue', linestyle='--', label='Balance Line')
colors = ['lightblue', 'lightgreen', 'lightcoral', 'lightyellow']
areas = ['Area 1', 'Area 2', 'Area 3', 'Area 4']
for i, ax in enumerate(axs.flat):
    if i == 0:
        x_data = symmetric_security
        y_data = symmetric_memory
    elif i == 1:
        x_data = symmetric_security
        y_data = symmetric_throughput
    elif i == 2:
        x_data = public_key_security
        y_data = public_key_memory
    else:
        x_data = public_key_security
        y_data = public_key_throughput


    # 计算区域的坐标范围
    #x_ticks = ax.get_xticks()

    #y_ticks = ax.get_yticks()
    x_min,  x_max = np.min(x_data), np.max(x_data)
    x_mean = (x_min+x_max)/2
    y_min, y_max = np.min(y_data), np.max(y_data)

    y_mean = (y_max+y_min)/2
    ax.set_xlim(x_min, x_max)
    ax.set_ylim(y_min, y_max)
    #print(x_ticks)
    #print(y_ticks)
    # 绘制区域
    #ax.set_xlim(x_min, x_max)
    #ax.set_ylim(y_min, y_max)

    ax.fill_between([x_mean, x_max], [y_mean, y_mean],[y_max,y_max], color=colors[3], alpha=0.3, label=areas[0])
    ax.fill_between([x_min, x_mean], [y_mean, y_mean], [y_max, y_max], color=colors[1], alpha=0.3, label=areas[1])
    ax.fill_between([x_min, x_mean], [y_min, y_min], [y_mean, y_mean], color=colors[0], alpha=0.3, label=areas[2])
    ax.fill_between([x_mean, x_max], [y_min, y_min], [y_mean, y_mean], color=colors[2], alpha=0.3, label=areas[3])
    # 添加十字轴
    ax.axhline(y_mean, color='gray', linestyle='--')
    ax.axvline(x_mean, color='gray', linestyle='--')
    for j in range(len(x_data)):
        if i == 0:
            if x_data[j] >= x_mean and y_data[j] <= y_mean:  # 标注区域4的点
                ax.scatter(x_data[j], y_data[j], color='red')
                ax.annotate(symmetric_algorithms[j], (x_data[j], y_data[j]), textcoords="offset points",
                            xytext=(-15, 10),
                            ha='center', fontsize=8)
        elif i == 1:
            if (x_data[j] >= x_mean and y_data[j] >= y_mean) :  # 标注区域4的点
                ax.scatter(x_data[j], y_data[j], color='red')
                ax.annotate(symmetric_algorithms[j], (x_data[j], y_data[j]), textcoords="offset points",
                            xytext=(-10, 10),
                            ha='center', fontsize=8)
        elif i == 2:
            if x_data[j] >= x_mean and y_data[j] == 314.2:  # 标注区域4的点
                ax.scatter(x_data[j], y_data[j], color='red')
                ax.annotate(public_key_algorithms[j], (x_data[j], y_data[j]), textcoords="offset points",
                            xytext=(15, -20),
                            ha='center', fontsize=8)
            if x_data[j] >= x_mean and y_data[j] ==316.2:  # 标注区域4的点
                ax.scatter(x_data[j], y_data[j], color='red')
                ax.annotate(public_key_algorithms[j], (x_data[j], y_data[j]), textcoords="offset points",
                            xytext=(25, 20),
                            ha='center', fontsize=8)
        else:
            if x_data[j] >= 0.31 and y_data[j] >= 83:  # 标注区域4的点
                ax.scatter(x_data[j], y_data[j], color='red')
                ax.annotate(public_key_algorithms[j], (x_data[j], y_data[j]), textcoords="offset points",
                            xytext=(-20, 20),
                            ha='center', fontsize=8)
    if i ==0 or i == 2:
        ax.legend(loc='upper left')
    else:
        ax.legend(loc='upper right')

plt.tight_layout()
plt.show()
