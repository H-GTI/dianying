from .utils import *


def getHotnessDataTop10():
    # 将热度列的字符串转换为浮点数
    df['hotness'] = df['hotness'].astype(int)

    # 提取电影名和热度值，根据热度值进行降序排序，并获取前20个记录
    top_movies = df[['title', 'hotness']].sort_values(by='hotness', ascending=False).head(10)

    # 获取电影名和热度值，并存入两个列表中
    row = top_movies['title'].tolist()
    columns = top_movies['hotness'].tolist()

    return row, columns

