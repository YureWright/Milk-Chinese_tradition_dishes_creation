from agent import mentor
from get_dict import extract_outer_dict
import sys
import json

#总负责人负责过滤指令与终稿审查
def working(prompt,logger):
    try:
        json_1 = extract_outer_dict(mentor(prompt))
        print(json_1)
        if "working" in json_1:
            if json_1["working"]:
                is_working = True
                agent_need = ""
            else:
                is_working = False
                agent_need = json_1["agent"]
            return is_working, agent_need
        else:
            logger.info("您输入的可能是菜谱，请重新输入")
            return working()
    except Exception as e: 
        logger.error(f"存在问题，问题为: {e}")
        return False, ""
    
def checking(prompt,logger):
    try:
        logger.info("正在审查终稿")
        json_2 = extract_outer_dict(mentor(json.dumps(prompt)+"请对以上终稿进行审查"))
        
        if "question" in json_2:
            if not json_2["question"]:
                is_modify = False
                agent_need = ""
                description=""
            else:
                is_modify = True
                agent_need = json_2["agent"]
                description= json_2["description"]
            return is_modify, agent_need,description
        else:
            sys.exit(1) 
    except Exception as e: 
        logger.error(f"程序出错：{e}，即将终止。")
        sys.exit(1)  