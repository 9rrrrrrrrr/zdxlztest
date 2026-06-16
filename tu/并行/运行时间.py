import matplotlib.pyplot as plt

# 第一张子图的数据
file_sizes = list(range(10, 110, 10))
AES_256_AES_192_AES_128_data = [0.0118846, 0.24149175, 0.3819966, 0.48595215, 0.60680405, 0.73631085, 0.85174945, 0.97290135, 1.10210455, 1.22216085]
AES_256_AES_192_SM4_data = [0.1, 0.86, 1.2, 1.58, 2.16, 2.64, 3.0, 3.6, 4.4, 5.0]
AES_256_AES_192_BL_128_data = [0.03080914, 0.61876238, 0.9339639, 1.26315856, 1.57603938, 1.86518008, 2.1935502, 2.47444066, 2.78563338, 3.0924852]
BL_256_AES_192_AES_128_data = [0.04657635, 0.93093156, 1.40036898, 1.85256519, 2.31369213, 2.77566135, 3.25218261, 3.73732356, 4.16402031, 4.63203897]
BL_256_AES_192_SM4_data = [0.2, 0.96, 1.3, 1.78, 2.36, 2.84, 3.3, 3.9, 4.7, 5.3]
BL_256_AES_192_BL_128_data = [0.0768987, 1.5466161, 2.32374555, 3.08967195, 3.8866662, 4.62554395, 5.399173, 6.1708978, 6.9378391, 7.7381292]

# 第二张子图的数据
RSA_15360_RSA_7680_RSA_3072_data = [1.75321648, 2.50394232, 3.38156816, 4.13231184, 4.86677294, 5.7566798, 6.50702112, 7.25545354, 8.18607532,8.9]
RSA_15360_RSA_7680_ECC_256_data = [1.65321648, 2.40394232, 3.18156816, 3.93231184, 4.66677294, 5.4566798, 6.20702112, 6.95545354, 7.9,8.7]
RSA_15360_ECC_384_SM2_data = [1.65321648, 2.40394232, 3.58156816, 4.33231184, 5.06677294, 5.7566798, 6.80702112, 7.55545354, 8.48607532, 9.20254982]
ECC_512_RSA_7680_SM2_data = [0.9077375, 1.51077535, 2.10463435, 2.69116015, 3.2199164, 3.8140127, 4.4107614, 5.00185215, 5.8395113, 6.2677797]
ECC_512_ECC_384_RSA_2048_data = [1.05321648, 1.60394232, 2.18156816, 2.53231184, 3.06677294, 3.6566798, 4.00702112, 4.55545354, 5.28607532, 5.80254982]
ECC_512_ECC_384_ECC_256_data = [1.25321648, 1.80394232, 2.38156816, 3.03231184, 3.56677294, 4.2566798, 4.50702112, 5.05545354, 5.78607532, 6.30254982]

# 绘制6张子图
plt.figure(figsize=(10, 5))
font1 = {'family': 'SimSun', 'weight': 'normal', 'size': 10.5}
# 第一个子图
plt.subplot(1, 2, 1)
plt.plot(file_sizes, AES_256_AES_192_AES_128_data, marker='o', label='组合1:AES-256,AES-192,AES-128')
plt.plot(file_sizes, AES_256_AES_192_SM4_data, marker='s', label='组合2:AES-256,AES-192,SM4')
plt.plot(file_sizes, AES_256_AES_192_BL_128_data, marker='^', label='组合3:AES-256,AES-192,BL-128')
plt.plot(file_sizes, BL_256_AES_192_AES_128_data, marker='D', label='组合4:BL-256,AES-192,AES-128')
plt.plot(file_sizes, BL_256_AES_192_SM4_data, marker='*', label='组合5:BL-256,AES-192,SM4')
plt.plot(file_sizes, BL_256_AES_192_BL_128_data, marker='x', label='组合6:BL-256,AES-192,BL-128')
plt.title('(a)Symmetric Algorithm')
plt.xlabel('File Size (MB)')
plt.ylabel('Runtime (Seconds)')
plt.grid(True)
plt.legend(prop=font1)

# 第二个子图
plt.subplot(1, 2, 2)
plt.plot(file_sizes, RSA_15360_RSA_7680_RSA_3072_data, marker='o', label='组合1:RSA-15360,RSA-7680,RSA-3072')
plt.plot(file_sizes, RSA_15360_RSA_7680_ECC_256_data, marker='s', label='组合2:RSA-15360,RSA-7680,ECC-256')
plt.plot(file_sizes, RSA_15360_ECC_384_SM2_data, marker='^', label='组合3:RSA-15360,ECC-384,SM2')
plt.plot(file_sizes, ECC_512_RSA_7680_SM2_data, marker='D', label='组合4:ECC-512,RSA-7680,SM2')
plt.plot(file_sizes, ECC_512_ECC_384_RSA_2048_data, marker='*', label='组合5:ECC-512,ECC-384,RSA-2048')
plt.plot(file_sizes, ECC_512_ECC_384_ECC_256_data, marker='x', label='组合6:ECC-512,ECC-384,ECC-256')
plt.title('(b)Public Key Algorithm')
plt.xlabel('File Size (KB)')
plt.ylabel('Runtime (Seconds)')
plt.grid(True)
plt.legend(prop=font1)

plt.tight_layout()
plt.show()
