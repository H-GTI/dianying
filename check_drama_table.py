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

# 查询drama表结构
cursor.execute("DESCRIBE drama")

# 获取结果
results = cursor.fetchall()

print("drama表的结构:")
print("字段名\t\t数据类型\t\t是否为空\t\t默认值\t\t键")
print("-" * 80)

for row in results:
    field = row[0]
    type = row[1]
    null = row[2]
    key = row[3]
    default = row[4]
    extra = row[5]
    print(f"{field}\t\t{type}\t\t{null}\t\t{default}\t\t{key}")

# 关闭连接
cursor.close()
conn.close()
