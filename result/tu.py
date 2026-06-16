from pylab import *
def aes_time():
    mpl.rcParams['font.sans-serif'] = ['SimHei']  # 添加这条可以让图形显示中文
    x_axis_data = [10, 20, 30, 40,50,60,70,80,90,100]
    aes_128_axis_data = [57.4963, 84.4398, 93.61806,121.9138,125.2294,134.0231,144.7054,158.685,166.9038,186.816]
    aes_192_axis_data = [58.5583, 85.9132, 94.67046, 124.0991,130.8922,140.4604,145.9809,161.8619,171.5677,189.7399]
    aes_256_axis_data = [60.3805, 86.8315, 95.04756, 124.6604,131.5461,143.111,152.3874,162.4002,179.0942,193.4422]
    sm4_axis_data = [62, 97, 118,140,155,165,179,192,210,235]
    # plot中参数的含义分别是横轴值，纵轴值，线的形状，颜色，透明度,线的宽度和标签
    plt.plot(x_axis_data, aes_128_axis_data,'y*-', label='AES-128')
    plt.plot(x_axis_data, aes_192_axis_data, 'g^-',label='AES-192')
    plt.plot(x_axis_data, aes_256_axis_data,'bs-',label='AES-256')
    plt.plot(x_axis_data, sm4_axis_data, 'ro-',label='sm4')
    # 显示标签，如果不加这句，即使在plot中加了label='一些数字'的参数，最终还是不会显示标签
    plt.legend(loc="best")
    plt.xlabel('文件大小(mb)')
    plt.ylabel('处理时间(ms)')

    plt.show()
    # plt.savefig('demo.jpg')  # 保存该图片
def aes_memory():
    mpl.rcParams['font.sans-serif'] = ['SimHei']  # 添加这条可以让图形显示中文

    x_axis_data = [10, 20, 30, 40,50,60,70,80,90,100]
    aes_128_axis_data = [57.4963, 84.4398, 93.61806,121.9138,125.2294,134.0231,144.7054,158.685,166.9038,186.816]
    aes_192_axis_data = [58.5583, 85.9132, 94.67046, 124.0991,130.8922,140.4604,145.9809,161.8619,171.5677,189.7399]
    aes_256_axis_data = [60.3805, 86.8315, 95.04756, 124.6604,131.5461,143.111,152.3874,162.4002,179.0942,193.4422]
    sm4_axis_data = [1.07812, 20.07812, 30.07812,40.07812,50.07812,60.07812,70.07812,80.07812,90.07812,100]
    # plot中参数的含义分别是横轴值，纵轴值，线的形状，颜色，透明度,线的宽度和标签
    plt.plot(x_axis_data, aes_128_axis_data,'y*-', label='AES-128')
    plt.plot(x_axis_data, aes_192_axis_data,'g^-', label='AES-192')
    plt.plot(x_axis_data, aes_256_axis_data,'bs-',label='AES-256')
    plt.plot(x_axis_data, sm4_axis_data, 'ro-',label='sm4')
    # 显示标签，如果不加这句，即使在plot中加了label='一些数字'的参数，最终还是不会显示标签
    plt.legend(loc="best")
    plt.xlabel('文件大小(mb)')
    plt.ylabel('所占内存(mb)')

    plt.show()

def aes_time_trade_off():
    mpl.rcParams['font.sans-serif'] = ['SimHei']  # 添加这条可以让图形显示中文

    security = [0.125,0.25,0.1875,0.375,0.25,0.5,0.25,0.5]
    time = [0.02199,0.02199, 0.02163, 0.02163,0.02141,0.02141, 0.04387,0.04387]
    plt.figure()
    plt.scatter(time,security, c='red', s=100, label='trade off')
    plt.xlabel("time", fontdict={'size': 16})
    plt.ylabel("security", fontdict={'size': 16})
    #plt.title("Title", fontdict={'size': 20})
    plt.legend(loc='best')
    plt.show()

def aes_memory_trade_off():
    mpl.rcParams['font.sans-serif'] = ['SimHei']  # 添加这条可以让图形显示中文

    security = [0.125,0.25,0.1875,0.375,0.25,0.5,0.25,0.5]
    memory = [1.35156,1.35156,1.34765, 1.34765,1.41796, 1.41796,1.07812,1.07812]
    plt.figure()
    plt.scatter(memory,security, c='red', s=100, label='trade off')
    plt.xlabel("memory", fontdict={'size': 16})
    plt.ylabel("security", fontdict={'size': 16})
    #plt.title("Title", fontdict={'size': 20})
    plt.legend(loc='best')
    plt.show()

def rsa_time():
    mpl.rcParams['font.sans-serif'] = ['SimHei']  # 添加这条可以让图形显示中文
    x_axis_data = [0.5, 1, 2, 3,4,5]
    rsa_2048_axis_data = [0.80, 1.5, 3.2, 4.5,6.3,8.0]
    rsa_3072_axis_data = [0.83, 2.2, 4.7, 6.0,7.0,9.8]
    rsa_7680_axis_data = [0.87, 2.9, 6.0, 6.8,7.5,10.5]
    rsa_15360_data = [0.91, 3.2, 6.4,7.3,8.0,13.0]
    SM2_axis_data = [0.035, 0.06, 0.11, 0.15, 0.2, 1.34]
    # plot中参数的含义分别是横轴值，纵轴值，线的形状，颜色，透明度,线的宽度和标签
    plt.plot(x_axis_data, rsa_2048_axis_data,'y*-', label='RSA-2048')
    plt.plot(x_axis_data, rsa_3072_axis_data, 'g^-',label='RSA-3072')
    plt.plot(x_axis_data, rsa_7680_axis_data,'bs-',label='RSA-7680')
    plt.plot(x_axis_data, rsa_15360_data, 'ro-',label='RSA-15360')
    plt.plot(x_axis_data, SM2_axis_data, 'c+-', label='SM2')
    # 显示标签，如果不加这句，即使在plot中加了label='一些数字'的参数，最终还是不会显示标签
    plt.legend(loc="best")
    plt.xlabel('文件大小(mb)')
    plt.ylabel('所占内存(mb)')

    plt.show()

def rsa_memory():
    mpl.rcParams['font.sans-serif'] = ['SimHei']  # 添加这条可以让图形显示中文
    x_axis_data = [0.5, 1, 2, 3,4,5]
    rsa_2048_axis_data = [0.32, 0.48, 0.95, 1.5,2.3,4.0]
    rsa_3072_axis_data = [0.35, 0.50, 1.1, 1.8,2.7,4.3]
    rsa_7680_axis_data = [0.37, 0.57, 1.3,2.0,3.5,5.0]
    rsa_15360_data = [0.39, 0.76, 1.5,2.5,4.0,6.0]
    SM2_axis_data = [0.4, 0.8, 1.8, 2.8, 4.3,6.9]
    # plot中参数的含义分别是横轴值，纵轴值，线的形状，颜色，透明度,线的宽度和标签
    plt.plot(x_axis_data, rsa_2048_axis_data,'y*-', label='RSA-2048')
    plt.plot(x_axis_data, rsa_3072_axis_data, 'g^-',label='RSA-3072')
    plt.plot(x_axis_data, rsa_7680_axis_data,'bs-',label='RSA-7680')
    plt.plot(x_axis_data, rsa_15360_data, 'ro-',label='RSA-15360')
    plt.plot(x_axis_data, SM2_axis_data, 'c+-', label='SM2')
    # 显示标签，如果不加这句，即使在plot中加了label='一些数字'的参数，最终还是不会显示标签
    plt.legend(loc="best")
    plt.xlabel('文件大小(mb)')
    plt.ylabel('所占内存(mb)')

    plt.show()

def rsa_time_trade_off():
    mpl.rcParams['font.sans-serif'] = ['SimHei']  # 添加这条可以让图形显示中文

    security = [0.109375,0.21875,0.125,0.25,0.1875,0.375,0.25,0.5,0.25,0.5]
    time = [0.8,0.8, 0.83 ,0.83,0.87,0.87, 0.91,0.91,0.035,0.035]
    plt.figure()
    plt.scatter(time,security, c='red', s=100, label='trade off')
    plt.xlabel("time", fontdict={'size': 16})
    plt.ylabel("security", fontdict={'size': 16})
    #plt.title("Title", fontdict={'size': 20})
    plt.legend(loc='best')
    plt.show()

def rsa_memory_trade_off():
    mpl.rcParams['font.sans-serif'] = ['SimHei']  # 添加这条可以让图形显示中文

    security = [0.109375,0.21875,0.125,0.25,0.1875,0.375,0.25,0.5,0.25,0.5]
    memory = [0.32, 0.32, 0.35, 0.35, 0.37, 0.37, 0.39, 0.39, 0.4, 0.4]
    plt.figure()
    plt.scatter(memory,security, c='red', s=100, label='trade off')
    plt.xlabel("memory", fontdict={'size': 16})
    plt.ylabel("security", fontdict={'size': 16})
    #plt.title("Title", fontdict={'size': 20})
    plt.legend(loc='best')
    plt.show()
#aes_time()
aes_memory()
#aes_time_trade_off()
#aes_memory_trade_off()

#rsa_time()
#rsa_memory()
#rsa_time_trade_off()
#rsa_memory_trade_off()
