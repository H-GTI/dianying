from utils.getCommentData import getCommentDataTop10

# 测试getCommentDataTop10函数
rowCasts, columnsCasts = getCommentDataTop10()

print("讨论数统计数据:")
print(f"电影名: {rowCasts}")
print(f"讨论数: {columnsCasts}")
print(f"数据长度: {len(rowCasts)} - {len(columnsCasts)}")

# 检查数据是否合理
if len(rowCasts) == len(columnsCasts) and len(rowCasts) > 0:
    print("\n数据生成成功！")
    print(f"最大讨论数: {max(columnsCasts)}")
    print(f"最小讨论数: {min(columnsCasts)}")
else:
    print("\n数据生成失败！")
