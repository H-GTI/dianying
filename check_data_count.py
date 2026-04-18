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

# 查询drama表中的数据量
cursor.execute("SELECT COUNT(*) FROM drama")
total_count = cursor.fetchone()[0]
print(f"drama表总数据量: {total_count}")

# 查询有评分的数据量
cursor.execute("SELECT COUNT(*) FROM drama WHERE rating IS NOT NULL AND rating != '' AND rating != '0'")
rating_count = cursor.fetchone()[0]
print(f"有评分的数据量: {rating_count}")

# 查询评分分布
cursor.execute("SELECT rating, COUNT(*) FROM drama WHERE rating IS NOT NULL AND rating != '' AND rating != '0' GROUP BY rating ORDER BY rating")
rating_distribution = cursor.fetchall()
print("\n评分分布:")
for rating, count in rating_distribution:
    print(f"评分 {rating}: {count} 个")

# 关闭连接
cursor.close()
conn.close()
