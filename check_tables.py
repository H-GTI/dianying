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

# 查询数据库中的所有表
cursor.execute("SHOW TABLES")
tables = cursor.fetchall()
print("数据库中的表:")
for table in tables:
    print(f"- {table[0]}")

# 查询每个表的数据量
print("\n各表数据量:")
for table in tables:
    table_name = table[0]
    cursor.execute(f"SELECT COUNT(*) FROM {table_name}")
    count = cursor.fetchone()[0]
    print(f"{table_name}: {count} 条数据")

# 关闭连接
cursor.close()
conn.close()
