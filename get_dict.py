import json

def extract_outer_dict(s):
    """
    提取字符串中最外层{}中的内容，并转换为字典
    
    参数:
        s: 包含字典的字符串
        
    返回:
        dict: 提取到的字典，如果提取失败则返回None
    """
    # 找到最外层的第一个{和最后一个}
    start = s.find('{')
    if start == -1:
        print("未找到左括号'{'")
        return None
    
    # 计算括号平衡，找到最外层的右括号
    balance = 1
    end = start + 1
    while end < len(s) and balance > 0:
        if s[end] == '{':
            balance += 1
        elif s[end] == '}':
            balance -= 1
        end += 1
    
    if balance != 0:
        print("括号不匹配，未找到对应的右括号'}'")
        return None
    
    # 提取最外层{}中的内容
    outer_content = s[start:end]
    
    try:
        # 尝试将提取的内容转换为字典
        result_dict = json.loads(outer_content)
        return result_dict
    except json.JSONDecodeError as e:
        print(f"解析字典失败: {e}")
        return None
    
def combine_dicts(*dicts):
    """合并多个字典，后面的字典会覆盖前面字典中相同的键"""
    combined = {}
    for d in dicts:
        if isinstance(d, dict):  # 只合并字典类型的参数
            combined.update(d)
        else:
            print(f"警告：跳过非字典类型的参数 {d}")
    return combined