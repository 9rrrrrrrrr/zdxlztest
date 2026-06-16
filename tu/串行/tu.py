import matplotlib.pyplot as plt

# 第一张子图的数据
file_sizes = list(range(10, 110, 10))
AES_256_data = [0.0251677, 0.5675658, 0.7472098, 0.9865633, 1.2362123, 1.5019033, 1.7319643, 1.972014, 2.2125889, 2.4653363]
AES_192_data = [0.0237692, 0.4829835, 0.7639932, 0.9719043, 1.2136081, 1.4726217, 1.7034989, 1.9458027, 2.2042091, 2.4443217]
AES_128_data = [0.0245449, 0.4869941, 0.7303383, 0.9713066, 1.2090824, 1.4529274, 1.701473, 1.9427197, 2.1815067, 2.4277878]
BF_256_data = [0.1552545, 3.1031052, 4.6678966, 6.1752173, 7.7123071, 9.2522045, 10.8406087, 12.4577452, 13.8800677, 15.4401299]
BF_192_data = [0.1537974, 3.0932322, 4.6474911, 6.1793439, 7.7733324, 9.2510879, 10.798346, 12.3417956, 13.8756782, 15.4762584]
BF_128_data = [0.1540457, 3.0938119, 4.6698195, 6.3157928, 7.8801969, 9.3259004, 10.967751, 12.3722033, 13.9281669, 15.462426]
SM4_data = [0.5, 4.3, 6, 7.9, 10.8, 13.2, 15, 18, 22, 25]

# 第二张子图的数据
AES_256_BF_256_data = [0.3430034, 6.790455, 10.0757655, 13.3981619, 16.8431794, 20.0860057, 23.4087085, 26.807451, 30.2035456, 33.5916675]
AES_256_SM4_data = [0.1275823, 2.7027093, 4.127492, 5.5193243, 7.1448696, 8.5338237, 10.097986, 12.2343798, 13.6107961, 15.0177005]
BF_256_SM4_data = [0.9430034, 8.790455, 12.0757655, 15.3981619, 17.8431794, 24.0860057, 30.4087085, 35.807451, 39.2035456, 45.5916675]

# 第三张子图的数据
AES_256_BF_256_SM4_data = [0.4660434, 9.3678148, 14.0300196, 18.7474751, 23.4246311, 28.0612619, 32.6872449, 37.3990296, 42.0727439, 46.9734378]
AES_192_BF_192_SM4_data = [0.4460434, 9.1678148, 13.0300196, 17.9474751, 22.0246311, 27.0612619, 32.06872449, 36.03990296, 41.0727439, 44.9734378]
AES_128_BF_128_SM4_data = [0.4260434, 9.0678148, 12.3300196, 16.7474751, 21.9246311, 26.0612619, 31.06872449, 35.3990296, 39.0727439, 45.9734378]
#第四张
rsa_2048 = [0.2077792, 0.3832697, 0.5605003, 0.7487952, 0.9064104, 1.0994014, 1.2885067, 1.4432903, 1.6203034, 1.8114596]
rsa_3072 = [0.3616203, 0.6384022, 0.9584488, 1.225513, 1.5127706, 1.7831074, 2.0829556, 2.3410703, 2.6460221, 2.9269515]
rsa_7680 = [1.815475, 3.0215507, 4.2092687, 5.3823203, 6.4398328, 7.6280254, 8.8215228, 10.0037043, 11.6790226, 12.5355594]
rsa_15360 = [8.7660824, 12.5197116, 16.9078408, 20.6615592, 24.3338647, 28.783399, 32.5351056, 36.2772677, 40.9303766, 44.5127491]

# ECC算法的加解密运行时间数据
ecc_512 = [5.7660824, 8.5197116, 11.9078408, 13.6615592, 16.3338647, 18.783399, 21.5351056, 24.2772677, 27.9303766, 30.5127491]
ecc_384 = [1.215475, 2.1215507, 3.3092687, 4.4823203, 5.7398328, 6.8280254, 8.0215228, 9.1037043, 10.4790226, 11.8355594]
ecc_256 = [0.1616203, 0.4384022, 0.7584488, 1.025513, 1.3127706, 1.5831074, 1.7829556, 2.1410703, 2.3460221, 2.6269515]

# SM2算法的加解密运行时间数据
sm2 = [0.9616203, 1.3384022, 1.7584488, 2.125513, 1.9127706, 2.5831074, 3.2829556, 4.1410703, 5.2460221, 6.5269515]

#第五张
rsa_2048_ecc_512 = [6.37660824, 9.05197116, 12.9078408, 15.06615592, 17.8338647, 20.783399, 23.15351056, 26.2772677, 29.0303766, 31.9127491]
rsa_3072_sm2 = [1.4616203, 1.8384022, 2.1584488, 2.525513, 2.8127706, 3.6831074, 4.2829556, 5.3410703, 7.3460221, 9.5269515]
ecc_512_sm2 = [6.7277027, 9.8581138, 13.6662896, 15.7870722, 18.2466353, 21.3665064, 24.8180612, 28.418338, 33.1763987, 37.0397006]

#第刘张
rsa_2048_ecc_256_sm2 = [1.3310198, 2.1600741, 3.0773979, 3.8998212, 4.1319516, 5.2656162, 6.3544179, 7.7254309, 9.2123476, 10.9653626]
rsa_7680_ecc_384_sm2 = [3.9925703, 6.4815036, 9.2769862, 11.9901536, 14.0924362, 17.0391582, 20.1260012, 23.2484789, 27.4040673, 30.8980703]
rsa_15360_ecc_512_sm2 = [14.5321648, 21.0394232, 28.8156816, 34.3231184, 40.6677294, 47.566798, 54.0702112, 60.5545354, 68.8607532, 75.0254982]


# 绘制6张子图
plt.figure(figsize=(12, 8))

# 第一个子图
plt.subplot(2, 3, 1)
plt.plot(file_sizes, AES_256_data, marker='o', label='AES-256')
plt.plot(file_sizes, AES_192_data, marker='s', label='AES-192')
plt.plot(file_sizes, AES_128_data, marker='^', label='AES-128')
plt.plot(file_sizes, BF_256_data, marker='D', label='BF-256')
plt.plot(file_sizes, BF_192_data, marker='*', label='BF-192')
plt.plot(file_sizes, BF_128_data, marker='x', label='BF-128')
plt.plot(file_sizes, SM4_data, marker='p', label='SM4')
plt.title('(a)Symmetric Algorithm Layer 1')
plt.xlabel('File Size (MB)')
plt.ylabel('Runtime (Seconds)')
plt.grid(True)
plt.legend()

# 第二个子图
plt.subplot(2, 3, 2)
plt.plot(file_sizes, AES_256_BF_256_data, marker='o', label='AES-256, BF-256')
plt.plot(file_sizes, AES_256_SM4_data, marker='s', label='AES-256, SM4')
plt.plot(file_sizes, BF_256_SM4_data, marker='^', label='BF-256, SM4')
plt.title('(b)Symmetric Algorithm Layer 2')
plt.xlabel('File Size (MB)')
plt.ylabel('Runtime (Seconds)')
plt.grid(True)
plt.legend()

# 第三个子图
plt.subplot(2, 3, 3)
plt.plot(file_sizes, AES_256_BF_256_SM4_data, marker='o', label='AES-256, BF-256, SM4')
plt.plot(file_sizes, AES_192_BF_192_SM4_data, marker='s', label='AES-192, BF-192, SM4')
plt.plot(file_sizes, AES_128_BF_128_SM4_data, marker='^', label='AES-128, BF-128, SM4')
plt.title('(c)Symmetric Algorithm Layer 3')
plt.xlabel('File Size (MB)')
plt.ylabel('Runtime (Seconds)')
plt.grid(True)
plt.legend()

#第四张
plt.subplot(2, 3, 4)
plt.plot(file_sizes,rsa_2048, marker='o', label='RSA-2048')
plt.plot(file_sizes,rsa_3072, marker='s', label='RSA-3072')
plt.plot(file_sizes,rsa_7680, marker='^', label='RSA-7680')
plt.plot(file_sizes,rsa_15360, marker='x', label='RSA-15360')
plt.plot(file_sizes,ecc_512, marker='D', label='ECC-512')
plt.plot(file_sizes,ecc_384, marker='*', label='ECC-384')
plt.plot(file_sizes,ecc_256, marker='p', label='ECC-256')
plt.plot(file_sizes,sm2, marker='+', label='SM2')

plt.title('(d)Public Key Algorithm Layer 1')
plt.xlabel('File Size (KB)')
plt.ylabel('Runtime (Seconds)')
plt.grid(True)
plt.legend()

#第五张
plt.subplot(2, 3, 5)
plt.plot(file_sizes,rsa_2048_ecc_512, marker='o', label='RSA-2048, ECC-512')
plt.plot(file_sizes,rsa_3072_sm2, marker='s', label='RSA-3072, SM2')
plt.plot(file_sizes,ecc_512_sm2, marker='^', label='ECC-512, SM2')
plt.title('(e)Public Key Algorithm Layer 2')
plt.xlabel('File Size (KB)')
plt.ylabel('Runtime (Seconds)')
plt.grid(True)
plt.legend()

#第六张
plt.subplot(2, 3, 6)
plt.plot(file_sizes,rsa_2048_ecc_256_sm2, marker='o', label='RSA-2048, ECC-256, SM2')
plt.plot(file_sizes,rsa_7680_ecc_384_sm2, marker='s', label='RSA-7680, ECC-384, SM2')
plt.plot(file_sizes,rsa_15360_ecc_512_sm2, marker='^', label='RSA-15360, ECC-512, SM2')
plt.title('(f)Public Key Algorithm Layer 3')
plt.xlabel('File Size (KB)')
plt.ylabel('Runtime (Seconds)')
plt.grid(True)
plt.legend()


plt.tight_layout()
plt.show()
