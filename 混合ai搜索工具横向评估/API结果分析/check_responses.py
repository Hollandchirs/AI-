import pandas as pd

# 读取Excel文件
df = pd.read_excel('/Users/hollandchirs/Downloads/API结果分析/API测试结果_混合AI搜索测试集_20250725.xlsx')

print('查看前10个问题和各工具的回答:')
for i in range(10):
    print(f'\n=== 问题{i+1} ===')
    print(f'问题: {df.iloc[i]["输入"]}')
    print(f'通义: {df.iloc[i]["原始实际输出—通义"]}')
    print(f'秘塔: {df.iloc[i]["实际输出—秘塔"]}')
    print(f'智谱: {df.iloc[i]["实际输出-智谱"]}')
    print(f'纳米: {df.iloc[i]["实际输出-纳米"]}')
    print('-' * 80)

# 查看一些可能有问题的回答
print('\n\n查看包含"没有"、"未找到"等关键词的回答:')
for i, row in df.iterrows():
    question = row['输入']
    tongyi = str(row['原始实际输出—通义'])
    
    if any(keyword in tongyi for keyword in ['没有', '未找到', '无法', '抱歉']):
        print(f'\n问题: {question}')
        print(f'通义回答: {tongyi}')
        print('-' * 50)