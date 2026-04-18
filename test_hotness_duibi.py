from utils.getHotness_duibi import getHotnessData_duibi

# 测试getHotnessData_duibi函数
wangju_data, dianshiju_data = getHotnessData_duibi()
row_wangju, columns_wangju = wangju_data
row_dianshiju, columns_dianshiju = dianshiju_data

print("网剧热度数据:")
print(f"电影名: {row_wangju}")
print(f"热度: {columns_wangju}")
print(f"数据长度: {len(row_wangju)} - {len(columns_wangju)}")

print("\n电视剧热度数据:")
print(f"电影名: {row_dianshiju}")
print(f"热度: {columns_dianshiju}")
print(f"数据长度: {len(row_dianshiju)} - {len(columns_dianshiju)}")

# 检查数据是否合理
if len(row_wangju) == len(columns_wangju) and len(row_wangju) > 0 and len(row_dianshiju) == len(columns_dianshiju) and len(row_dianshiju) > 0:
    print("\n数据生成成功！")
    print(f"网剧最大热度: {max(columns_wangju)}")
    print(f"电视剧最大热度: {max(columns_dianshiju)}")
else:
    print("\n数据生成失败！")
