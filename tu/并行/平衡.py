import matplotlib.pyplot as plt
import numpy as np

# 对称算法数据
symmetric_algorithms = [
    'AES-256, AES-192, SM4', 'AES-256, AES-192, BL-128', 'AES-256, BL-192, AES-128',
    'AES-256, BL-192, SM4', 'AES-256, BL-192, BL-128', 'BL-256, AES-192, AES-128',
    'BL-256, AES-192, SM4', 'BL-256, AES-192, BL-128', 'BL-256, BL-192, AES-128',
    'BL-256, BL-192, SM4', 'BL-256, BL-192, BL-128'
]

symmetric_security = [
    0.19375, 0.19375, 0.19375, 0.19375, 0.19375, 0.19375,
    0.19375, 0.19375, 0.19375, 0.19375, 0.19375
]

# 在安全值上添加微小随机值，使数据点更加分散
symmetric_security = [s + np.random.uniform(-0.002, 0.002) for s in symmetric_security]

symmetric_memory = [
    132.8, 112.8, 115.1, 114.5, 94.5, 96.8, 113.8, 93.8, 96.1, 95.5, 75.5
]

symmetric_throughput = [
    85160.9586, 40566.43185, 42356.10221, 35993.89114, 40561.41115,
    39343.04797, 40102.99486, 46185.13416, 46113.28541, 40820.82173,
    55469.10395
]
public_key_algorithms = [
    'RSA-15360, RSA-7680, RSA-3072',
    'RSA-15360, RSA-7680, RSA-2048',
    'RSA-15360, RSA-7680, SM2',
    'RSA-15360, RSA-7680, ECC-256',
    'RSA-15360, ECC-384, RSA-3072',
    'RSA-15360, ECC-384, RSA-2048',
    'RSA-15360, ECC-384, SM2',
    'RSA-15360, ECC-384, ECC-256',
    'ECC-512, RSA-7680, RSA-3072',
    'ECC-512, RSA-7680, RSA-2048',
    'ECC-512, RSA-7680, SM2',
    'ECC-512, RSA-7680, ECC-256',
    'ECC-512, ECC-384, RSA-3072',
    'ECC-512, ECC-384, RSA-2048',
    'ECC-512, ECC-384, SM2',
    'ECC-512, ECC-384, ECC-256'
]
public_key_security = [
    0.18125, 0.1795625, 0.18125, 0.18125, 0.18125, 0.1765625, 0.18125,
    0.18125, 0.18125, 0.1765625, 0.18125, 0.18125, 0.18125, 0.1765625,
    0.18125, 0.18125
]
public_key_security = [s + np.random.uniform(-0.002, 0.002) for s in public_key_security]

public_key_memory = [
    259.5, 255.4, 255.7, 292.3, 292.3, 288.2, 288.5, 325.1, 290.5, 286.4,
    286.7, 323.3, 323.3, 319.2, 319.5, 356.1
]

public_key_throughput = [
    103.2949369,
    103.2949369,
    103.2949369,
    107.2971504,
    103.2949369,
    103.2949369,
    100.2815334,
    103.2949369,
    153.4358841,
    153.7681257,
    153.7681257,
    153.7681257,
    174.2262872,
    175.9842531,
    174.2262872,
    180.9443745

]


# 创建2x2子图
fig, axs = plt.subplots(2, 2, figsize=(10, 10))

# 对称算法安全性与吞吐量平衡
axs[0, 0].scatter(symmetric_security, symmetric_memory, color='black')
axs[0, 0].set_xlabel('Security')
axs[0, 0].set_ylabel('Memory')
axs[0, 0].set_title('(a)Symmetric Algorithm - Security vs Memory')

# 对称算法安全性与内存消耗平衡
axs[0, 1].scatter(symmetric_security, symmetric_throughput, color='black')
axs[0, 1].set_xlabel('Security')
axs[0, 1].set_ylabel('Throughput')
axs[0, 1].set_title('(b)Symmetric Algorithm - Security vs Throughput')
# 公钥算法安全性与吞吐量平衡
axs[1, 0].scatter(public_key_security, public_key_memory, color='black')
axs[1, 0].set_xlabel('Security')
axs[1, 0].set_ylabel('Memory')
axs[1, 0].set_title('(c)Public Key Algorithm - Security vs Memory')

# 公钥算法安全性与内存消耗平衡
axs[1, 1].scatter(public_key_security, public_key_throughput, color='black')
axs[1, 1].set_xlabel('Security')
axs[1, 1].set_ylabel('Throughput')
axs[1, 1].set_title('(d)Public Key Algorithm - Security vs Throughput')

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
            if x_data[j] >= x_mean and y_data[j] <= 76:  # 标注区域4的点
                ax.scatter(x_data[j], y_data[j], color='red')
                ax.annotate(symmetric_algorithms[j], (x_data[j], y_data[j]), textcoords="offset points",
                            xytext=(-35, 10),
                            ha='center', fontsize=8)
        elif i == 1:
            if (x_data[j] >= x_mean and y_data[j] >= 80000) :  # 标注区域4的点
                ax.scatter(x_data[j], y_data[j], color='red')
                ax.annotate(symmetric_algorithms[j], (x_data[j], y_data[j]), textcoords="offset points",
                            xytext=(-15, -20),
                            ha='center', fontsize=8)
        elif i == 2:
            if x_data[j] >= x_mean and y_data[j] <= 255.5:  # 标注区域4的点
                ax.scatter(x_data[j], y_data[j], color='red')
                ax.annotate(public_key_algorithms[j], (x_data[j], y_data[j]), textcoords="offset points",
                            xytext=(-55, 20),
                            ha='center', fontsize=8)
        else:
            if x_data[j] >= x_mean and y_data[j] >= 180:  # 标注区域4的点
                ax.scatter(x_data[j], y_data[j], color='red')
                ax.annotate(public_key_algorithms[j], (x_data[j], y_data[j]), textcoords="offset points",
                            xytext=(-15, -20),
                            ha='center', fontsize=8)
    ax.legend(loc='upper left')


plt.tight_layout()
plt.show()
