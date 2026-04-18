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

# 检查dramayuyue表中的classify列数据
cursor.execute("SELECT DISTINCT classify FROM dramayuyue")
classifies = cursor.fetchall()

print("dramayuyue表中的classify列数据:")
for classify in classifies:
    print(classify[0])

# 检查是否包含电视剧、综艺、网剧
cursor.execute("SELECT COUNT(*) FROM dramayuyue WHERE classify = '电视剧'")
tv_count = cursor.fetchone()[0]
print(f"\n包含'电视剧'的记录数: {tv_count}")

cursor.execute("SELECT COUNT(*) FROM dramayuyue WHERE classify = '综艺'")
zoyi_count = cursor.fetchone()[0]
print(f"包含'综艺'的记录数: {zoyi_count}")

cursor.execute("SELECT COUNT(*) FROM dramayuyue WHERE classify = '网剧'")
wangju_count = cursor.fetchone()[0]
print(f"包含'网剧'的记录数: {wangju_count}")

# 关闭连接
cursor.close()
conn.close()
