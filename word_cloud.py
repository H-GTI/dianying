import jieba
from PIL import Image
import numpy as np
from matplotlib import pyplot as plt
from wordcloud import WordCloud
import random
from utils.query import querys
from utils.utils import typeList
import matplotlib
import re
import os

matplotlib.use('Agg')  # 使用非交互式后端
import matplotlib.pyplot as plt


def getImageByComments(comments):
    text = ''
    for i in comments:
        text = text + i['content']

    # 分词
    cut = jieba.cut(text)
    string = ' '.join(cut)

    img = Image.open('./static/img/2.png')
    img_arr = np.array(img)
    wc = WordCloud(
        background_color='white',
        # mask=img_arr,
        font_path='STHUPO.TTF'
    )
    wc.generate_from_text(string)

    # 绘制图片
    flg = plt.figure(1)
    plt.imshow(wc)
    plt.axis('off')

    randomInt = random.randint(1, 100000000)
    plt.savefig(f'./static/img/{randomInt}.png')
    # 关闭图形
    plt.close()
    return f'./static/img/{randomInt}.png'


def getImageByAuthor(field, targetImage, resImage):
    sql = 'select {} from drama'.format(field)
    data = querys(sql, [], 'select')
    text = ''
    for i in data:
        text = text + i[0]

    # 分词
    cut = jieba.cut(text)
    string = ' '.join(cut)

    img = Image.open(targetImage)
    img_arr = np.array(img)
    wc = WordCloud(
        background_color='white',
        mask=img_arr,
        font_path='STHUPO.TTF'
    )
    wc.generate_from_text(string)

    # 绘制图片
    flg = plt.figure(1)
    plt.imshow(wc)
    plt.axis('off')

    randomInt = random.randint(1, 100000000)
    plt.savefig(resImage)
    # 关闭图形
    plt.close()


# getImageByAuthor('title', './static/img/2.png', './static/img/title_cloud.png')
# getImageByAuthor('summary', './static/img/2.png', './static/img/summary_cloud.png')


def getCastsDataTop():
    castsList = typeList('casts')
    castsObj = {}
    for i in castsList:
        if castsObj.get(i, -1) == -1:
            castsObj[i] = 1
        else:
            castsObj[i] = castsObj[i] + 1
    castsObj = sorted(castsObj.items(), key=lambda x: x[1], reverse=True)[:100]
    row = []
    columns = []
    for i in castsObj:
        row.append(i[0])
        columns.append(i[1])
    # print(row,columns)
    return row, columns


def getImageByCasts(targetImage, resImage):
    # 假设getCastsDataTop20()返回演员名单和频率列表
    castsList, castsFrequency = getCastsDataTop()
    # print(castsList, castsFrequency)
    # 将演员名单和频率结合起来，生成一个用于生成词云的文本字符串
    text = ' '.join([name + ' ' * freq for name, freq in zip(castsList, castsFrequency)])

    # 打开目标图片并获取其形状
    img = Image.open(targetImage)
    img_arr = np.array(img)

    # 创建词云对象
    wc = WordCloud(
        background_color='white',
        mask=img_arr,
        font_path='STHUPO.TTF'
    )

    # 生成词云
    wc.generate_from_text(text)

    # 绘制词云图
    flg = plt.figure(1)
    plt.imshow(wc)
    plt.axis('off')

    # 保存词云图
    randomInt = random.randint(1, 100000000)
    plt.savefig(resImage)

    # 关闭绘图
    plt.close()


getImageByCasts('./static/img/2.png', './static/img/cloud_cloud.png')
print('生成词云图成功~')

# def getImageByComments(comments):
#     text = ''
#     for i in comments:
#         text = text + i['content']
#
#     # 分词
#     cut = jieba.cut(text)
#     string = ' '.join(cut)
#
#     img = Image.open('./static/img/2.png')
#     img_arr = np.array(img)
#     wc = WordCloud(
#         background_color='white',
#         mask=img_arr,
#         font_path='STHUPO.TTF'
#     )
#     wc.generate_from_text(string)
#
#     # 绘制图片
#     flg = plt.figure(1)
#     plt.imshow(wc)
#     plt.axis('off')
#
#     randomInt = random.randint(1, 100000000)
#     plt.savefig(f'./static/img/{randomInt}.png')
#     return f'./static/img/{randomInt}.png'
#
#
# def getImageByAuthor(field, targetImage, resImage):
#     sql = 'select {} from movie'.format(field)
#     data = querys(sql, [], 'select')
#     text = ''
#     for i in data:
#         text = text + i[0]
#
#     # 分词
#     cut = jieba.cut(text)
#     string = ' '.join(cut)
#
#     img = Image.open(targetImage)
#     img_arr = np.array(img)
#     wc = WordCloud(
#         background_color='white',
#         mask=img_arr,
#         font_path='STHUPO.TTF'
#     )
#     wc.generate_from_text(string)
#
#     # 绘制图片
#     flg = plt.figure(1)
#     plt.imshow(wc)
#     plt.axis('off')
#
#     randomInt = random.randint(1, 100000000)
#     plt.savefig(resImage)
#
#
# getImageByAuthor('title', './static/img/2.png', './static/img/title_cloud.png')
# getImageByAuthor('summary', './static/img/2.png', './static/img/summary_cloud.png')
#
#
# def getImageByCasts(targetImage, resImage):
#     castsList = typeList('casts')
#     text = ''
#     for i in castsList:
#         text = text + i
#
#     # 分词
#     cut = jieba.cut(text)
#     string = ' '.join(cut)
#
#     img = Image.open(targetImage)
#     img_arr = np.array(img)
#     wc = WordCloud(
#         background_color='white',
#         mask=img_arr,
#         font_path='STHUPO.TTF'
#     )
#     wc.generate_from_text(string)
#
#     # 绘制图片
#     flg = plt.figure(1)
#     plt.imshow(wc)
#     plt.axis('off')
#
#     randomInt = random.randint(1, 100000000)
#     plt.savefig(resImage)
#
#
# getImageByCasts('./static/img/2.png', './static/img/cloud_cloud.png')
