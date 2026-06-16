import matplotlib.pyplot as plt
import numpy as np

# 提供的安全值和吞吐量值
security_values = [0.25, 0.188, 0.125, 0.25, 0.188, 0.125, 0.25, 0.4375, 0.390625, 0.34375, 0.4375, 0.390625, 0.33984375, 0.2890625, 0.390625, 0.34375, 0.2890625, 0.234375, 0.34375, 0.4375, 0.390625, 0.34375, 0.578125, 0.54296875, 0.5078125, 0.54296875, 0.504882813, 0.466796875, 0.5078125, 0.466796875, 0.42578125]
throughput_values = [380.6638076, 386.4902423, 391.3195369, 61.76677873, 61.87396916, 61.47705792, 42.1714461, 28.49640834, 30.53858967, 31.26776578, 25.57954668, 30.53858967, 30.86419753, 31.16147309, 27.63819095, 30.74343208, 30.8988764, 31.07344633, 28.79581152, 23.73792166, 25.65298507, 26.19047619, 23.66825574, 25.2293578, 25.46296296, 25.11415525, 25.58139535, 25.94339623, 25.70093458, 25.94339623, 26.19047619]

# 随机化数据点位置
security_values = [val + np.random.normal(0, 0.01) for val in security_values]
throughput_values = [val + np.random.normal(0, 10) for val in throughput_values]

# 绘制散点图
plt.figure(figsize=(10, 6))

# 绘制散点图，并标记高性能密码组合
for sec_val, thr_val in zip(security_values, throughput_values):
    color = 'blue'
    size = 50
    if sec_val > 0.4 and thr_val > 300:
        color = 'red'  # 标记高安全值和高吞吐量值的密码组合为红色
        size = 100
    plt.scatter(sec_val, thr_val, color=color, s=size)

# 添加标签和注释
plt.title('Scatter Plot of Security vs. Throughput')
plt.xlabel('Security Value')
plt.ylabel('Throughput Value')
plt.grid(True)

# 绘制平衡线
x_values = np.linspace(0, 0.6, 100)
y_values = 500 * x_values  # 假设一个简单的线性关系
plt.plot(x_values, y_values, color='green', linestyle='--')

# 显示图例
plt.legend(['Balance Line', 'Low Performance', 'High Performance'], loc='upper right')

# 添加注释
plt.text(0.35, 200, 'Optimal Performance', color='red')

# 显示图形
plt.show()
