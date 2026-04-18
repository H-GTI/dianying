from utils.getHomeData import getRateEcharData

# 测试getRateEcharData函数
row, columns = getRateEcharData()

print("评分数据:")
print(f"评分值: {row}")
print(f"计数: {columns}")
print(f"数据长度: {len(row)} - {len(columns)}")

# 检查数据是否合理
if len(row) == len(columns) and len(row) > 0:
    print("\n数据生成成功！")
    print(f"最小评分: {min(row)}")
    print(f"最大评分: {max(row)}")
    print(f"最大计数: {max(columns)}")
else:
    print("\n数据生成失败！")
