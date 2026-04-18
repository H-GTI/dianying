import pymysql

# 连接数据库
conn = pymysql.connect(
    host='localhost',
    user='root',
    password='123456',
    database='dbdrama',
    port=3306
)

# 创建游标
cursor = conn.cursor()

# 查询movie表的结构
cursor.execute("DESCRIBE movie")
columns = cursor.fetchall()

print("movie表的列:")
for column in columns:
    print(f"{column[0]}: {column[1]}")

# 关闭连接
cursor.close()
conn.close()
