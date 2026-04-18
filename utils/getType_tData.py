from .utils import *


def getTypeData_dianshiju():
    # 所有类型分布饼图
    # 初始化一个字典来存储类型及其计数
    typesObj = {}

    # 遍历所有电影DataFrame
    for _, row in df.iterrows():
        # 获取当前行的type列
        type = row['type']
        # 计数每种类型
        if typesObj.get(type, -1) == -1:
            typesObj[type] = 1
        else:
            typesObj[type] += 1

    # 将typesObj转换为所需的格式
    typesData = []
    for key, item in typesObj.items():
        typesData.append(
            {
                'name': key,
                'value': item
            }
        )

    return typesData


def getTypeData_zoyi():
    # 热门类型TOP10饼图
    # 初始化一个字典来存储类型及其计数
    typesObj = {}

    # 遍历所有电影DataFrame
    for _, row in df.iterrows():
        # 获取当前行的type列
        type = row['type']
        # 计数每种类型
        if typesObj.get(type, -1) == -1:
            typesObj[type] = 1
        else:
            typesObj[type] += 1

    # 按计数排序，取前10个
    sorted_types = sorted(typesObj.items(), key=lambda x: x[1], reverse=True)[:10]

    # 将sorted_types转换为所需的格式
    typesData = []
    for key, item in sorted_types:
        typesData.append(
            {
                'name': key,
                'value': item
            }
        )

    return typesData


def getTypeData_wangju():
    # 类型数量统计饼图（按数量区间）
    # 初始化一个字典来存储类型及其计数
    typesObj = {}

    # 遍历所有电影DataFrame
    for _, row in df.iterrows():
        # 获取当前行的type列
        type = row['type']
        # 计数每种类型
        if typesObj.get(type, -1) == -1:
            typesObj[type] = 1
        else:
            typesObj[type] += 1

    # 按计数区间分组
    rangeObj = {'0-10': 0, '11-20': 0, '21-30': 0, '31-40': 0, '40+': 0}
    for count in typesObj.values():
        if count <= 10:
            rangeObj['0-10'] += 1
        elif count <= 20:
            rangeObj['11-20'] += 1
        elif count <= 30:
            rangeObj['21-30'] += 1
        elif count <= 40:
            rangeObj['31-40'] += 1
        else:
            rangeObj['40+'] += 1

    # 将rangeObj转换为所需的格式
    typesData = []
    for key, item in rangeObj.items():
        typesData.append(
            {
                'name': key,
                'value': item
            }
        )

    return typesData
