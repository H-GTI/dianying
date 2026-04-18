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

# 查询movie表中的rate列数据
cursor.execute("SELECT rate FROM movie LIMIT 20")
rates = cursor.fetchall()

print("movie表中的rate列数据:")
for rate in rates:
    print(rate[0])

# 检查rate列的统计信息
cursor.execute("SELECT COUNT(*), AVG(rate), MIN(rate), MAX(rate) FROM movie WHERE rate > 0")
stats = cursor.fetchone()
print(f"\nrate列统计信息:")
print(f"总记录数: {stats[0]}")
print(f"平均评分: {stats[1]}")
print(f"最低评分: {stats[2]}")
print(f"最高评分: {stats[3]}")

# 检查评分分布
cursor.execute("SELECT rate, COUNT(*) FROM movie WHERE rate > 0 GROUP BY rate ORDER BY rate")
distribution = cursor.fetchall()
print(f"\n评分分布:")
for rate, count in distribution:
    print(f"{rate}: {count}")

# 关闭连接
cursor.close()
conn.close()
