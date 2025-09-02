import pandas as pd
import numpy as np
import re

# 读取Excel文件
df = pd.read_excel('/Users/hollandchirs/Downloads/API结果分析/API测试结果_混合AI搜索测试集_20250725.xlsx')

# 定义错误类型识别函数
def analyze_response_quality(response):
    if pd.isna(response) or response == '':
        return '无回答'
    
    response = str(response).strip()
    
    # 检查是否为无效回答
    invalid_patterns = [
        r'搜索结果.*没有.*信息',
        r'未找到.*相关信息',
        r'搜索结果.*未提供',
        r'无法.*获取.*信息',
        r'抱歉.*无法.*提供',
        r'很抱歉.*没有.*信息',
        r'搜索结果.*不包含',
        r'没有.*具体.*信息',
        r'暂时.*无法.*获取'
    ]
    
    for pattern in invalid_patterns:
        if re.search(pattern, response, re.IGNORECASE):
            return '信息缺失'
    
    # 检查是否为过时信息
    outdated_patterns = [
        r'截至.*\d{4}年\d{1,2}月\d{1,2}日',
        r'最新.*为.*\d{4}年',
        r'数据.*更新.*\d{4}',
        r'信息.*可能.*过时',
        r'建议.*查询.*最新'
    ]
    
    for pattern in outdated_patterns:
        if re.search(pattern, response, re.IGNORECASE):
            return '信息过时'
    
    # 检查是否为不准确信息
    inaccurate_patterns = [
        r'可能.*不准确',
        r'仅供参考',
        r'具体.*请.*确认',
        r'建议.*核实',
        r'信息.*可能.*有误'
    ]
    
    for pattern in inaccurate_patterns:
        if re.search(pattern, response, re.IGNORECASE):
            return '信息不确定'
    
    # 检查回答长度是否过短（可能信息不完整）
    if len(response) < 20:
        return '回答过简'
    
    # 如果都不匹配，认为是正确回答
    return '正确'

# 分析各工具的回答质量
tools = {
    '通义': '原始实际输出—通义',
    '秘塔': '实际输出—秘塔', 
    '秘塔增强': '实际输出—秘塔增强召回',
    '智谱': '实际输出-智谱',
    '纳米': '实际输出-纳米'
}

results = {}

for tool_name, col_name in tools.items():
    if col_name in df.columns:
        # 分析每个回答的质量
        quality_analysis = df[col_name].apply(analyze_response_quality)
        
        # 统计各类错误
        error_counts = quality_analysis.value_counts()
        total_responses = len(df[col_name].dropna())
        
        results[tool_name] = {
            '总回答数': total_responses,
            '错误统计': error_counts.to_dict(),
            '准确率': (error_counts.get('正确', 0) / total_responses * 100) if total_responses > 0 else 0
        }
        
        print(f"\n=== {tool_name} 错误类型分析 ===")
        print(f"总回答数: {total_responses}")
        print(f"准确率: {results[tool_name]['准确率']:.2f}%")
        print("错误类型分布:")
        for error_type, count in error_counts.items():
            percentage = (count / total_responses * 100) if total_responses > 0 else 0
            print(f"  {error_type}: {count}次 ({percentage:.2f}%)")

# 生成汇总表
print("\n=== 错误类型汇总对比 ===")
print("工具名称\t总数\t正确\t信息缺失\t信息过时\t信息不确定\t回答过简\t无回答\t准确率")
for tool_name, data in results.items():
    total = data['总回答数']
    errors = data['错误统计']
    correct = errors.get('正确', 0)
    missing = errors.get('信息缺失', 0)
    outdated = errors.get('信息过时', 0)
    uncertain = errors.get('信息不确定', 0)
    brief = errors.get('回答过简', 0)
    no_answer = errors.get('无回答', 0)
    accuracy = data['准确率']
    
    print(f"{tool_name}\t{total}\t{correct}\t{missing}\t{outdated}\t{uncertain}\t{brief}\t{no_answer}\t{accuracy:.2f}%")

# 保存详细分析结果到文件
with open('错误类型详细分析.txt', 'w', encoding='utf-8') as f:
    f.write("AI搜索工具错误类型详细分析报告\n")
    f.write("=" * 50 + "\n\n")
    
    for tool_name, data in results.items():
        f.write(f"{tool_name} 详细分析:\n")
        f.write(f"总回答数: {data['总回答数']}\n")
        f.write(f"准确率: {data['准确率']:.2f}%\n")
        f.write("错误类型分布:\n")
        for error_type, count in data['错误统计'].items():
            percentage = (count / data['总回答数'] * 100) if data['总回答数'] > 0 else 0
            f.write(f"  {error_type}: {count}次 ({percentage:.2f}%)\n")
        f.write("\n")

print("\n详细分析结果已保存到 '错误类型详细分析.txt' 文件")