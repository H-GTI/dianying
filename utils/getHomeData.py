from .utils import *
from .query import *


def getHomeData():
    maxMovieLen = len(df)  # 总个数

    # 将 'rate' 和 'hotness',‘comment_count’列转换为数字类型
    df['rate'] = pd.to_numeric(df['rate'], errors='coerce')
    df['hotness'] = pd.to_numeric(df['hotness'], errors='coerce')
    df['comment_count'] = pd.to_numeric(df['comment_count'], errors='coerce')
    # 处理 NaN 值，这里选择删除含有 NaN 的行
    df.dropna(subset=['rate', 'hotness'], inplace=True)
    # 再次尝试获取最高评分和热度，这次应该没有 NaN 值
    maxRate = df['rate'].max()  # 最高评分
    maxHotness = df['hotness'].max()  # 最高热度

    # 计算最多演员出场
    castsList = typeList('casts')
    maxCasts = max(castsList, key=castsList.count)

    # 计算总共类型个数
    typesList = typeList('type')
    maxTypes = len(set(typesList))

    maxComment = df['comment_count'].max()  # 最高评论数

    return maxMovieLen, maxRate, maxCasts, maxHotness, maxTypes, maxComment


# 电影种类饼状图
def getTypesEcharData():
    typesList = typeList('type')  # [xx,xx,xx]
    typeObj = {}
    for i in typesList:
        if typeObj.get(i, -1) == -1:
            typeObj[i] = 1
        else:
            typeObj[i] = typeObj[i] + 1

    typeEcharData = []
    for key, value in typeObj.items():
        typeEcharData.append({
            'name': key,
            'value': value
        })
    return typeEcharData


def getRateEcharData():
    # 重新加载数据，确保使用原始数据
    from .utils import con
    import pandas as pd
    df_original = pd.read_sql('select * from movie', con=con)
    
    # 将rate列转换为数字类型
    df_original['rate'] = pd.to_numeric(df_original['rate'], errors='coerce')
    
    # 排除评分为0或NaN的数据
    rateList = df_original[df_original['rate'] > 0]['rate'].values
    
    # 按0.5分的间隔分组
    rateObj = {}
    for rate in rateList:
        # 四舍五入到最近的0.5
        rounded_rate = round(rate * 2) / 2
        if rateObj.get(rounded_rate, -1) == -1:
            rateObj[rounded_rate] = 1
        else:
            rateObj[rounded_rate] += 1
    
    # 按评分排序
    sorted_rates = sorted(rateObj.keys())
    sorted_counts = [rateObj[rate] for rate in sorted_rates]
    
    # 返回键（评分）和值（评分出现的次数）
    return sorted_rates, sorted_counts
