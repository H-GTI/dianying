import pandas as pd
from sqlalchemy import create_engine

con = create_engine('mysql+pymysql://root:123456@localhost:3306/dbdrama')
con_yuyue = create_engine('mysql+pymysql://root:123456@localhost:3306/dbdrama')
df = pd.read_sql('select * from movie', con=con)
df_yuyue = pd.read_sql('select * from dramayuyue', con=con_yuyue)


# print(df)
# print(df_yuyue)

# 传入字段参数 返回一个列表
def typeList(type):
    type_data = df[type].values
    # print(type_data)
    type_data = list(map(lambda x: x.split(','), type_data))
    # print(type_data)
    typeList = []
    for i in type_data:
        for j in i:
            if j != '0' and j != '未知':
                typeList.append(j)
    return typeList

# 优化版
# def typeList(type):
#     # 使用 Pandas 的 explode 函数将逗号分隔的字符串拆分为多行，并去除值为 '0' 的项
#     type_values = df[type].str.split(',').explode().loc[lambda x: x != '0']
#     return type_values.tolist()


# a = typeList('casts')
# print(a,type(a))
# for i in a:
#     if i == '0':
#         print(i)
