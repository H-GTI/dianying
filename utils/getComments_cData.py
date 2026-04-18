from .utils import *
import json
import sys
from PIL import Image
import numpy as np
import matplotlib
matplotlib.use('Agg')  # 使用非交互式后端
from matplotlib import pyplot as plt
from wordcloud import WordCloud
import random

sys.path.append('..')
from word_cloud import *


# def getCommentsImage(searchIpt):
#     searchName = list(df.loc[df['title'].str.contains(searchIpt)]['title'])[0]
#     comments = df[df['title'] == searchName]['comments'].values[0]
#     comments = json.loads(comments)
#     resSrc = getImageByComments(comments)
#     return resSrc, searchName



def getCommentsImage(searchIpt):
    searchResults = df.loc[df['title'].str.contains(searchIpt)]
    if searchResults.empty:
        return "不存在此电影", None  # 如果没有搜索结果，返回消息和 None

    searchName = searchResults['title'].values[0]
    
    # 由于movie表中没有comments列，我们使用电影的标题和摘要作为词云图的数据源
    try:
        # 获取电影的标题和摘要
        movie_title = searchName
        movie_summary = searchResults['summary'].values[0] if 'summary' in searchResults.columns else ''
        
        # 合并标题和摘要作为词云图的数据源
        text = movie_title + ' ' + movie_summary
        
        # 生成词云图
        img = Image.open('./static/img/2.png')
        img_arr = np.array(img)
        wc = WordCloud(
            background_color='white',
            # mask=img_arr,
            font_path='STHUPO.TTF'
        )
        wc.generate_from_text(text)
        
        # 绘制图片
        flg = plt.figure(1)
        plt.imshow(wc)
        plt.axis('off')
        
        randomInt = random.randint(1, 100000000)
        img_path = f'./static/img/{randomInt}.png'
        plt.savefig(img_path)
        # 关闭图形
        plt.close()
        
        return img_path, searchName
    except Exception as e:
        return f"生成词云图时出错: {str(e)}", searchName  # 生成词云图时出错，返回错误消息和电影名
