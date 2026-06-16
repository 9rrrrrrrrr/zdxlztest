import matplotlib.pyplot as plt
import numpy as np

# 对称算法数据
symmetric_algorithms = [
    'AES-256', 'AES-192', 'AES-128',
    'BF-256', 'BF-192', 'BF-128',
    'SM4',
    'AES-256, BF-256', 'AES-256, BF-192', 'AES-256, BF-128',
    'AES-256, SM4', 'AES-192, BF-256', 'AES-192, BF-192', 'AES-192, BF-128',
    'AES-192, SM4', 'AES-128, BF-256', 'AES-128, BF-192', 'AES-128, BF-128',
    'AES-128, SM4', 'BF-256, SM4', 'BF-192, SM4', 'BF-128, SM4',
    'AES-256, BF-256, SM4', 'AES-256, BF-192, SM4', 'AES-256, BF-128, SM4',
    'AES-192, BF-256, SM4', 'AES-192, BF-192, SM4', 'AES-192, BF-128, SM4',
    'AES-128, BF-256, SM4', 'AES-128, BF-192, SM4', 'AES-128, BF-128, SM4'
]

symmetric_safety = [
    0.25, 0.188, 0.125,
    0.25, 0.188, 0.125,
    0.25,
    0.4375, 0.390625, 0.34375,
    0.4375, 0.390625, 0.33984375, 0.2890625,
    0.390625, 0.34375, 0.2890625, 0.234375,
    0.34375, 0.4375, 0.390625, 0.34375,
    0.578125, 0.54296875, 0.5078125,
    0.54296875, 0.504882813, 0.466796875, 0.5078125,
    0.466796875, 0.42578125
]

symmetric_throughputs = [119047.619, 126021.18, 129006.7032, 67300.79824, 67376.48044, 66912.2015, 45900.5705, 31422.11593, 31271.51582, 32018.19215, 27756.14805, 31271.51582, 31604.93827, 31909.34844, 28301.50754, 31481.27446, 31640.44944, 31819.20904, 29486.91099, 25665.32993, 26268.65672, 26819.04762, 25553.93323, 25834.86239, 26074.07407, 25716.89498, 26195.34884, 26566.03774, 26317.75701, 26566.03774, 26819.04762]


symmetric_memory = [
    46.1, 44.2, 42.5,
    27.1, 25.9, 24.8,
    22.5,
    58.2, 56.8, 55.5,
    52.1, 56.2, 56, 55.2,
    51.5, 52.5, 51.8, 50.9,
    48.7, 32.8, 31.9, 31.2,
    70.3, 69.9, 69, 67,
    65.9, 65, 65, 63.9,
    62.3
]

# 公钥算法数据
public_key_algorithms = [
    'RSA-2048', 'RSA-3072', 'RSA-7680', 'RSA-15360',
    'ECC-512', 'ECC-384', 'ECC-256', 'SM2',
    'RSA-2048, ECC-512', 'RSA-2048, ECC-384', 'RSA-2048, ECC-256', 'RSA-2048, SM2',
    'RSA-3072, ECC-512', 'RSA-3072, ECC-384', 'RSA-3072, ECC-256', 'RSA-3072, SM2',
    'RSA-7680, ECC-512', 'RSA-7680, ECC-384', 'RSA-7680, ECC-256', 'RSA-7680, SM2',
    'RSA-15360, ECC-512', 'RSA-15360, ECC-384', 'RSA-15360, ECC-256', 'RSA-15360, SM2',
    'ECC-512, SM2', 'ECC-384, SM2', 'ECC-256, SM2',
    'RSA-2048, ECC-512, SM2', 'RSA-2048, ECC-384, SM2', 'RSA-2048, ECC-256, SM2',
    'RSA-3072, ECC-512, SM2', 'RSA-3072, ECC-384, SM2', 'RSA-3072, ECC-256, SM2',
    'RSA-7680, ECC-512, SM2', 'RSA-7680, ECC-384, SM2', 'RSA-7680, ECC-256, SM2',
    'RSA-15360, ECC-512, SM2', 'RSA-15360, ECC-384, SM2', 'RSA-15360, ECC-256, SM2'
]

public_key_safety = [
    0.109375, 0.125, 0.1875, 0.25,
    0.125, 0.1875, 0.25, 0.25,
    0.220703125, 0.276367188, 0.35203125, 0.234375,
    0.2890625, 0.34375, 0.2890625, 0.33984375,
    0.390625, 0.34375, 0.390625, 0.4375,
    0.33203125, 0.34375, 0.390625, 0.4375,
    0.34375, 0.390625, 0.4375, 0.415527344,
    0.457275391, 0.499023438, 0.42578125,
    0.466796875, 0.5078125, 0.466796875,
    0.504882813, 0.54296875, 0.5078125,
    0.54296875, 0.578125
]

public_key_throughputs = [546.1921558, 333.8014281, 76.88406283, 20.65898739, 30.68717683, 87.1131436, 387.956099, 184.088946, 28.58720815, 75.13045564, 226.8361333, 137.6838837, 28.10354922, 69.08407001, 179.423553, 134.2220892, 21.93295196, 40.8397957, 64.16752153, 54.23360123, 12.34690086, 16.6988378, 19.61449889, 18.57450354, 26.30259809, 59.13142783, 124.8475623, 25.09415616, 53.35513586, 101.6195574, 24.97674682, 52.82714362, 99.72128156, 19.59798472, 33.42460767, 47.58196845, 12.34690086, 14.13453125, 16.16893101]


public_key_memory = [
    78.3, 82.4, 86.9, 90.2,
    121.2, 119.7, 115.2, 78.6,
    131.9, 130.2, 125.3, 88,
    133, 130, 126, 90,
    138, 136, 134, 94,
    145, 142, 139, 99,
    131, 130, 128, 142,
    140, 138, 152, 148,
    146, 160, 158, 156,
    170, 165, 161
]
# 请将数据填充至对称算法数据中

# 创建画布和子图
fig, axs = plt.subplots(2, 2, figsize=(10, 10))

# 绘制对称算法安全性与内存消耗的平衡图

axs[0, 0].scatter(symmetric_safety, symmetric_memory, color='black')

axs[0, 0].set_title('(a) Symmetric Algorithm: Safety vs Memory')
axs[0, 0].set_xlabel('Safety')
axs[0, 0].set_ylabel('Memory')

# 绘制对称算法安全性与吞吐量的平衡图
axs[0, 1].scatter(symmetric_safety, symmetric_throughputs, color='black')
axs[0, 1].set_title('(b) Symmetric Algorithm: Safety vs Throughput')
axs[0, 1].set_xlabel('Safety')
axs[0, 1].set_ylabel('Throughput')

# 绘制公钥算法安全性与内存消耗的平衡图
axs[1, 0].scatter(public_key_safety, public_key_memory, color='black')
axs[1, 0].set_title('(c) Public Key Algorithm: Safety vs Memory')
axs[1, 0].set_xlabel('Safety')
axs[1, 0].set_ylabel('Memory')

# 绘制公钥算法安全性与吞吐量的平衡图
axs[1, 1].scatter(public_key_safety, public_key_throughputs, color='black')
axs[1, 1].set_title('(d) Public Key Algorithm: Safety vs Throughput')
axs[1, 1].set_xlabel('Safety')
axs[1, 1].set_ylabel('Throughput')


colors = ['lightblue', 'lightgreen', 'lightcoral', 'lightyellow']
areas = ['Area 1', 'Area 2', 'Area 3', 'Area 4']
for i, ax in enumerate(axs.flat):
    if i == 0:
        x_data = symmetric_safety
        y_data = symmetric_memory
    elif i == 1:
        x_data = symmetric_safety
        y_data = symmetric_throughputs
    elif i == 2:
        x_data = public_key_safety
        y_data = public_key_memory
    else:
        x_data = public_key_safety
        y_data = public_key_throughputs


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
        if i ==0:
            if x_data[j] >= x_mean and y_data[j] <= y_mean:  # 标注区域4的点
                ax.scatter(x_data[j], y_data[j], color='red')
                ax.annotate(symmetric_algorithms[j], (x_data[j], y_data[j]), textcoords="offset points", xytext=(-15, 10),
ha='center', fontsize=8)
        elif i == 1:
            if (x_data[j] >= x_mean and y_data[j] >= 31400) or (x_data[j] >= 0.2 and y_data[j] >= 100000):  # 标注区域4的点
                ax.scatter(x_data[j], y_data[j], color='red')
                ax.annotate(symmetric_algorithms[j], (x_data[j], y_data[j]), textcoords="offset points",
                            xytext=(-15, 10),
                            ha='center', fontsize=8)
        elif i == 2:
            if x_data[j] >= x_mean and y_data[j] <= y_mean:  # 标注区域4的点
                ax.scatter(x_data[j], y_data[j], color='red')
                ax.annotate(public_key_algorithms[j], (x_data[j], y_data[j]), textcoords="offset points",
                            xytext=(-15, 10),
                            ha='center', fontsize=8)
        else:
            if x_data[j] >= x_mean and y_data[j] >= 200:  # 标注区域4的点
                ax.scatter(x_data[j], y_data[j], color='red')
                ax.annotate(public_key_algorithms[j], (x_data[j], y_data[j]), textcoords="offset points",
                            xytext=(-15, 10),
                            ha='center', fontsize=8)
    if i ==0 or i == 2:
        ax.legend(loc='upper left')

    else:
        ax.legend(loc='upper right')


plt.tight_layout()
plt.show()
