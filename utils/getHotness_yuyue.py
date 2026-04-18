from .utils import *
import re


def getHotnessData_yuyueTop10():
    # 创建一个新的列来存储转换后的数值
    def convert_to_int(x):
        # 检查是否存在'万人'，如果存在，去除'万人'并乘以10000
        if '万人已预约' in x:
            return int(float(x.replace('万人已预约', ''))) * 10000
        # 否则，去除'人已预约'并返回数值
        elif '人已预约' in x:
            return int(float(x.replace('人已预约', '')))
        # 如果没有匹配，返回None
        return None

    df_yuyue['overbook_int'] = df_yuyue['overbook'].apply(convert_to_int)

    # 检查是否有任何转换后的数据为None，这可能意味着转换失败
    if df_yuyue['overbook_int'].apply(lambda x: x is None).any():
        print("存在转换失败的数据，请检查原始数据格式。")

    # 现在你可以基于整数比较大小
    top_movies = df_yuyue.sort_values(by='overbook_int', ascending=False).head(10)

    # 获取名和热分类，并存入两个列表中
    row = top_movies['title'].tolist()
    felei = top_movies['classify'].tolist()
    # 拼接
    row_data = []
    for title, classify in zip(row, felei):
        row_data.append(title.strip() + " (" + classify.strip() + ")")

    columns = top_movies['overbook_int'].tolist()

    return row_data, columns
