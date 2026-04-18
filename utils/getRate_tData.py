from .utils import *
import re


def getAllTypes():
    return list(set(typeList('type')))


# 评分
def getAllRateDataByType(type):
    rateList = df['rate'].map(lambda x: float(x)).values
    # 排除评分为0的数据
    rateList = [rating for rating in rateList if rating > 0]
    if type == 'all':
        # 如果请求所有类型，则直接排序
        rateList.sort()
    else:
        typeList = df['type'].map(lambda x: x.split(sep=','))
        oldRateList = df['rate'].values
        rateList = []
        for i, item in enumerate(typeList):
            if type in item:
                rateList.append(oldRateList[i])

    rateObj = {}
    for i in rateList:
        if rateObj.get(i, -1) == -1:
            rateObj[i] = 1
        else:
            rateObj[i] = rateObj[i] + 1
    return list(rateObj.keys()), list(rateObj.values())
