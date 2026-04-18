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

# 查询网剧和电视剧的记录
cursor.execute("SELECT title, types, hotness FROM movie WHERE (types LIKE '%网剧%' OR types LIKE '%电视剧%') AND hotness > 0 LIMIT 20")

# 获取结果
results = cursor.fetchall()

print("查询到的网剧和电视剧记录:")
print(f"共找到 {len(results)} 条记录")
print("\n标题\t\t\t\t类型\t\t\t热度")
print("-" * 80)

for row in results:
    title = row[0]
    types = row[1]
    hotness = row[2]
    print(f"{title[:20]}\t{types[:20]}\t{hotness}")

# 关闭连接
cursor.close()
conn.close()
