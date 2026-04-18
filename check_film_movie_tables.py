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

# 查询film表结构
print("film表的结构:")
cursor.execute("DESCRIBE film")
film_columns = cursor.fetchall()
for row in film_columns:
    print(f"{row[0]}: {row[1]}")

print("\nmovie表的结构:")
cursor.execute("DESCRIBE movie")
movie_columns = cursor.fetchall()
for row in movie_columns:
    print(f"{row[0]}: {row[1]}")

# 关闭连接
cursor.close()
conn.close()
