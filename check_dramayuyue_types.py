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

# 查询dramayuyue表中的所有列
cursor.execute("DESCRIBE dramayuyue")
columns = cursor.fetchall()
print("dramayuyue表的列:")
for column in columns:
    print(f"{column[0]}: {column[1]}")

# 查询dramayuyue表中的数据
cursor.execute("SELECT * FROM dramayuyue LIMIT 5")
data = cursor.fetchall()
print("\ndramayuyue表中的数据:")
for row in data:
    print(row)

# 关闭连接
cursor.close()
conn.close()
