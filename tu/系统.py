import matplotlib.pyplot as plt

# 创建画布和子图
fig, ax = plt.subplots(figsize=(10, 8))

# 设置标题
ax.set_title("商用密码应用自动化评估及密码改造系统")

# 绘制系统管理模块及其功能
ax.annotate('系统管理模块', xy=(0.5, 0.95), xytext=(0.5, 1.05),
             arrowprops=dict(facecolor='black', shrink=0.05),
             fontsize=12, ha='center', va='center')
ax.annotate('用户管理', xy=(0.2, 0.85), fontsize=10, ha='center', va='center')
ax.annotate('权限管理', xy=(0.35, 0.85), fontsize=10, ha='center', va='center')
ax.annotate('项目管理', xy=(0.5, 0.85), fontsize=10, ha='center', va='center')
ax.annotate('工具管理', xy=(0.65, 0.85), fontsize=10, ha='center', va='center')

# 绘制自动化测评模块及其子模块
ax.annotate('自动化测评模块', xy=(0.5, 0.65), xytext=(0.5, 0.75),
             arrowprops=dict(facecolor='black', shrink=0.05),
             fontsize=12, ha='center', va='center')
ax.annotate('任务模块', xy=(0.3, 0.55), fontsize=10, ha='center', va='center')
ax.annotate('项目模块', xy=(0.4, 0.55), fontsize=10, ha='center', va='center')
ax.annotate('工具测评模块', xy=(0.5, 0.55), fontsize=10, ha='center', va='center')
ax.annotate('存储模块', xy=(0.6, 0.55), fontsize=10, ha='center', va='center')
ax.annotate('安全模块', xy=(0.7, 0.55), fontsize=10, ha='center', va='center')

# 绘制工具测评模块的子模块
ax.annotate('工具测评模块', xy=(0.5, 0.35), xytext=(0.5, 0.45),
             arrowprops=dict(facecolor='black', shrink=0.05),
             fontsize=12, ha='center', va='center')
ax.annotate('协议分析测评工具', xy=(0.35, 0.25), fontsize=10, ha='center', va='center')
ax.annotate('机密性检测工具', xy=(0.65, 0.25), fontsize=10, ha='center', va='center')

# 绘制密码改造模块及其子模块
ax.annotate('密码改造模块', xy=(0.5, 0.15), xytext=(0.5, 0.05),
             arrowprops=dict(facecolor='black', shrink=0.05),
             fontsize=12, ha='center', va='center')
ax.annotate('密码使用方案产生模块', xy=(0.2, 0.05), fontsize=10, ha='center', va='center')
ax.annotate('分类分级模块', xy=(0.35, 0.05), fontsize=10, ha='center', va='center')
ax.annotate('密评模型预设模块', xy=(0.5, 0.05), fontsize=10, ha='center', va='center')
ax.annotate('密码应用评估模块', xy=(0.65, 0.05), fontsize=10, ha='center', va='center')
ax.annotate('服务器和密码使用方案选择模块', xy=(0.8, 0.05), fontsize=10, ha='center', va='center')

# 设置坐标轴不可见
ax.axis('off')

# 显示图形
plt.show()
