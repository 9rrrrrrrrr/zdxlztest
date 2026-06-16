import matplotlib.pyplot as plt
import numpy as np

# 数据
models = ['Serial', 'Parallel', 'Hybrid']

# 对称算法数据
security_symmetric = [0.54296875, 0.19375, 0.269921875]
memory_symmetric = [69.9, 94.5, 124.6]
throughput_symmetric = [25553.93323, 134752, 63209.87654]

# 公钥算法数据
security_public = [0.466796875, 0.18125, 0.257421875]
memory_public = [160, 286.7, 335.8]
throughput_public = [19.5979, 153.7681, 79.7841]

x = np.arange(len(models))  # 模型的数量
width = 0.35  # 柱状图宽度

# 创建画布和子图
fig, axs = plt.subplots(1, 3, figsize=(12, 4))

# 安全值柱状图
bars1 = axs[0].bar(x - width/2, security_symmetric, width, label='Symmetric', color='skyblue', hatch='//')
bars2 = axs[0].bar(x + width/2, security_public, width, label='Public Key', color='lightgreen', hatch='..')
axs[0].set_ylabel('Security')
axs[0].set_title('(a)')
axs[0].set_xticks(x)
axs[0].set_xticklabels(models)
axs[0].legend()

# 内存消耗柱状图
bars3 = axs[1].bar(x - width/2, memory_symmetric, width, label='Symmetric', color='skyblue', hatch='//')
bars4 = axs[1].bar(x + width/2, memory_public, width, label='Public Key', color='lightgreen', hatch='..')
axs[1].set_ylabel('Memory')
axs[1].set_title('(b)')
axs[1].set_xticks(x)
axs[1].set_xticklabels(models)
axs[1].legend()

# 吞吐量柱状图（取log10）
bars5 = axs[2].bar(x - width/2, np.log10(throughput_symmetric), width, label='Symmetric', color='skyblue', hatch='//')
bars6 = axs[2].bar(x + width/2, np.log10(throughput_public), width, label='Public Key', color='lightgreen', hatch='..')
axs[2].set_ylabel('Log10(Throughput)')
axs[2].set_title('(c)')
axs[2].set_xticks(x)
axs[2].set_xticklabels(models)
axs[2].legend()

plt.tight_layout()
plt.show()
