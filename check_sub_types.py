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

# 查询所有包含"网剧"或"电视剧"的sub_type值
cursor.execute("SELECT DISTINCT sub_type FROM movie WHERE sub_type LIKE '%网剧%' OR sub_type LIKE '%电视剧%' LIMIT 20")

# 获取结果
results = cursor.fetchall()

print("包含'网剧'或'电视剧'的sub_type值:")
print(f"共找到 {len(results)} 条记录")
print("-" * 80)

for row in results:
    print(row[0])

# 关闭连接
cursor.close()
conn.close()
