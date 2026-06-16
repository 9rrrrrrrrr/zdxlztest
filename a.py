import pymysql
import sqlparse
from cn.ffcs.devops.common.getResource import queryResource


def ssh_command(ssh, command):
    stdin, stdout, stderr = ssh.exec_command(command)
    return stdout.read().decode(), stderr.read().decode()


def check_and_create_user(cursor, user, password):
    cursor.execute(f"SELECT User FROM mysql.user WHERE User='{user}';")
    if not cursor.fetchone():
        cursor.execute(f"CREATE USER '{user}'@'%' IDENTIFIED BY '{password}';")
        print(f"User {user} created.")
    else:
        print(f"User {user} already exists.")


def check_and_create_database(cursor, db_name):

    cursor.execute(f"CREATE DATABASE IF NOT EXISTS {db_name} CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci;")
    print(f"Database {db_name} created.")


def grant_privileges(cursor, user, db_name):
    try:
        cursor.execute(f"GRANT ALL PRIVILEGES ON {db_name}.* TO '{user}'@'%';")
        cursor.execute("FLUSH PRIVILEGES;")
        print(f"Privileges granted to {user} on {db_name}.")
    except Exception as e:
        raise ValueError(f"授权用户失败: {user}\nError: {e}")


def execute_sql_file(cursor, file_path):
    cursor.execute(f"USE csp;")

    # Read the SQL file
    # 2.0版本
    with open(file_path, 'r', encoding='utf-8') as sql_file:
        sql_script = sqlparse.split(sql_file)

        for command in sql_script:
            command = command.strip()
            if command:
                try:
                    cursor.execute(command)
                    # cursor.commit()
                    print(f"Command executed successfully: {command}")
                except Exception as e:
                    print(f"Error executing command: {command}\nError: {e}")
                    # raise ValueError(f"Error executing command: {command}\nError: {e}")

    # 1.0版本
    # with open(file_path, 'r') as sql_file:
    #     sql_script = sql_file.read()
    #
    # sql_commands = sql_script.split(';')
    #
    # for command in sql_commands:
    #     command = command.strip()
    #     if command:
    #         try:
    #             cursor.execute(command)
    #             # cursor.commit()
    #             print(f"Command executed successfully: {command}")
    #         except Exception as e:
    #             # print(f"Error executing command: {command}\nError: {e}")
    #             raise ValueError(f"Error executing command: {command}\nError: {e}")


def run_sql_files(cursor, directory):
    cursor.execute(f"USE csp;")

    # 读取SQL文件
    init_table_sql_file_path = directory + '/init/table-2.0.sql'
    init_data_sql_file_path = directory + '/init/data-2.0.sql'
    # iter_table_sql_file_path = directory + '/iteration/table.sql'
    iter_data_sql_file_path = directory + '/iteration/data.sql'

    # init Sql File
    execute_sql_file(cursor, init_table_sql_file_path)
    execute_sql_file(cursor, init_data_sql_file_path)
    # iteration Sql File
    # execute_sql_file(cursor, iter_table_sql_file_path)
    execute_sql_file(cursor, iter_data_sql_file_path)


def install(ssh_ip, sql_path="/app/pkg/sql", port="23306", username="root", password="dRyiRy#%uCPKbCzP1",
            new_username="csp",
            new_password="cspzdxlz2022"):
    """
    指定mysql地址，创建新用户，执行csp的初始化sql,建表，新增数据
    """
    # ssh_ip@部署节点@RESOURCE@GROUP(更多)
    # port@mysql访问端口@GROUP(更多)
    # username@mysql远程访问账户名@GROUP(更多)
    # password@mysql远程访问密码@GROUP(更多)
    # new_username@mysql新建用户名@GROUP(更多)
    # new_password@mysql新建用户密码@GROUP(更多)
    # sql_path@sql_path@GROUP(更多)

    ssh_ip = queryResource(ssh_ip)[0]["resource_ip"]
    username = username.strip()
    password = password.strip()
    port = int(str(port).strip())
    new_username = new_username.strip()
    new_password = new_password.strip()

    if len(new_password) < 8:
        raise ValueError(f"新建mysql用户:{new_username}的登录密码{new_password}长度不足8位")

    try:
        connection = pymysql.connect(host=ssh_ip,
                                     user=username,
                                     password=password,
                                     database='mysql',
                                     port=port,
                                     cursorclass=pymysql.cursors.DictCursor)
        print("Connected to MySQL")
    except Exception as e:
        # print(f"Error connecting to MySQL: {e}")
        msg = f"Error connecting to MySQL: {e}"
        raise ValueError(msg)

    try:
        with connection.cursor() as cursor:
            # 检查并创建用户
            check_and_create_user(cursor, new_username, new_password)

            # 检查并创建数据库
            check_and_create_database(cursor, 'csp')

            # 授权
            grant_privileges(cursor, new_username, 'csp')

            # 执行SQL文件
            run_sql_files(cursor, sql_path)

            # 提交更改
            connection.commit()
    finally:
        connection.close()
        print("MySQL connection closed")
        print("csp初始化脚本执行成功！")

    # for ssh_host in host_list:
    #
    #     if not ssh_host:
    #         continue
    #     else:
    #         print(f"ssh_host: {ssh_host}")
    #         # 获取MySQL连接
    #         try:
    #             connection = pymysql.connect(host=ssh_host,
    #                                          user=username,
    #                                          password=password,
    #                                          database='mysql',
    #                                          port=port,
    #                                          cursorclass=pymysql.cursors.DictCursor)
    #             print("Connected to MySQL")
    #         except Exception as e:
    #             # print(f"Error connecting to MySQL: {e}")
    #             msg = f"Error connecting to MySQL: {e}"
    #             raise ValueError(msg)
    #
    #         try:
    #             with connection.cursor() as cursor:
    #                 # 检查并创建用户
    #                 check_and_create_user(cursor, new_username, new_password)
    #
    #                 # 检查并创建数据库
    #                 check_and_create_database(cursor, 'csp')
    #
    #                 # 授权
    #                 grant_privileges(cursor, new_username, 'csp')
    #
    #                 # 执行SQL文件
    #                 run_sql_files(cursor, sql_path)
    #
    #                 # 提交更改
    #                 connection.commit()
    #         finally:
    #             connection.close()
    #             print("MySQL connection closed")
    #             print("csp初始化脚本执行成功！")


if __name__ == "__main__":
    install()