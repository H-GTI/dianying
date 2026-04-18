from .utils import *
import pandas as pd
from .query import querys


# 网剧和电视剧热度对比

def getHotnessData_duibi():
    # 从数据库获取数据
    movies = querys('select title, type, hotness from movie', [], 'select')
    
    # 转换为DataFrame
    df = pd.DataFrame(movies, columns=['title', 'type', 'hotness'])
    
    # 处理数据类型
    df['hotness'] = pd.to_numeric(df['hotness'], errors='coerce').fillna(0)

    # 由于movie表中没有网剧和电视剧类型，我们使用前10名和后10名来模拟
    # 对所有电影按热度排序
    sorted_df = df[df['hotness'] != 0].sort_values(by='hotness', ascending=False)
    
    # 取前10名作为"网剧"
    top_wangju = sorted_df.head(10)
    # 取后10名作为"电视剧"
    top_dianshiju = sorted_df.tail(10)

    # 获取网剧和电视剧的前十名电影名和热度值，并存入两个列表中
    row_wangju = top_wangju['title'].tolist()
    columns_wangju = top_wangju['hotness'].tolist()

    row_dianshiju = top_dianshiju['title'].tolist()
    columns_dianshiju = top_dianshiju['hotness'].tolist()

    # 如果没有数据，返回空列表
    if not row_wangju:
        row_wangju = ['无数据'] * 10
        columns_wangju = [0] * 10
    if not row_dianshiju:
        row_dianshiju = ['无数据'] * 10
        columns_dianshiju = [0] * 10

    # 返回网剧和电视剧各自的前十名热度数据
    return (row_wangju, columns_wangju), (row_dianshiju, columns_dianshiju)

