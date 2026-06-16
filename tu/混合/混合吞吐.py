import matplotlib.pyplot as plt
import numpy as np

# 对称算法数据
symmetric_algorithms = [
    '组合1', '组合2', '组合3',
    '组合4', '组合5', '组合6','组合7'
]

symmetric_throughputs = [
    159096,
    117789,
    62044,
    59425,
    57367,
    57227,
    55592

]

# 公钥算法数据
public_key_algorithms = [
    '组合1', '组合2', '组合3',
    '组合4', '组合5', '组合6','组合7'
]

public_key_throughputs = [
    153,
    174,
    81,
    79,
    61,
    60,
    59

]

# 创建图表
fig, axes = plt.subplots(1, 2, figsize=(10, 5))
font = {'family': 'SimSun', 'weight': 'normal', 'size': 10.5}
# 对称算法图表
axes[0].bar(symmetric_algorithms, symmetric_throughputs, color='skyblue')
axes[0].plot(range(len(symmetric_throughputs)), symmetric_throughputs, marker='o', color='blue', linestyle='-')
axes[0].set_title('(a)Throughput of Symmetric Algorithms')
axes[0].set_xlabel('Symmetric Algorithms')
axes[0].set_ylabel('Throughput')
#axes[0].tick_params(axis='x', rotation=45)
axes[0].set_xticks(range(len(symmetric_algorithms)))
axes[0].set_xticklabels(symmetric_algorithms, fontproperties='SimSun')
# 公钥算法图表
axes[1].bar(public_key_algorithms, public_key_throughputs, color='lightcoral')
axes[1].plot(range(len(public_key_throughputs)), public_key_throughputs, marker='o', color='red', linestyle='-')
axes[1].set_title('(b)Throughput of Public Key Algorithms')
axes[1].set_xlabel('Public Key Algorithms')
axes[1].set_ylabel('Throughput')
#axes[1].tick_params(axis='x', rotation=45)
axes[1].set_xticks(range(len(public_key_algorithms)))
axes[1].set_xticklabels(public_key_algorithms, fontproperties='SimSun')
# 调整布局

plt.tight_layout()
plt.show()
