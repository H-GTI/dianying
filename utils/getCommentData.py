from .utils import *


def getCommentDataTop10():
    # 将热度列的字符串转换为浮点数
    df['comment_count'] = df['comment_count'].astype(int)

    # 提取电影名和热度值，根据热度值进行降序排序，并获取前20个记录
    top_movies = df[['title', 'comment_count']].sort_values(by='comment_count', ascending=False).head(10)
    top_movies = top_movies.sort_values(by='comment_count', ascending=True)
    # 获取电影名和热度值，并存入两个列表中
    row = top_movies['title'].tolist()
    columns = top_movies['comment_count'].tolist()

    return row, columns
