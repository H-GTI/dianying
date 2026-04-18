from .utils import *


def getLikesDataTop10():
    # 将热度列的字符串转换为浮点数
    df['hotness'] = df['hotness'].astype(int)
    # 筛选出热度过万的电影
    hot_movies = df[df['hotness'] > 10000]
    # print(hot_movies)
    # 提取筛选后的热度过万的电影名和热度值，根据热度值进行降序排序，并获取前10个记录
    top_hot_movies = hot_movies[['title', 'hotness']].sort_values(by='hotness', ascending=False).head(10)

    # 获取电影名和热度值，并存入两个列表中
    row = top_hot_movies['title'].tolist()
    columns = top_hot_movies['hotness'].tolist()

    return row, columns
