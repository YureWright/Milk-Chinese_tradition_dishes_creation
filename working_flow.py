from agent import dachu,yyshi,whjia,dpjia,mentor
from get_dict import extract_outer_dict
import json

#工作流程

def working_flow(prompt,logger):
    logger.info("大厨正在创作")
    json_a=extract_outer_dict(dachu(prompt))
    count_yyshi=0
    if count_yyshi<1:
        logger.info("营养师正在评估")
        json_b=extract_outer_dict(yyshi(json_a))
        json_a=extract_outer_dict(dachu(prompt + json.dumps(json_a) + "下是营养师的修改意见，请根据修改意见完善你的菜谱设计，输出格式不变" + json.dumps(json_b)
))
        count_yyshi+=1
    json_b=extract_outer_dict(yyshi(json_a))
    logger.info("文学家正在创作")
    json_c=extract_outer_dict(whjia(prompt+json.dumps(json_a)+json.dumps(json_b)))
    logger.info("专家正在点评")
    json_d=extract_outer_dict(dpjia(prompt+json.dumps(json_a)+json.dumps(json_b)+json.dumps(json_c)))
    return json_a,json_b,json_c,json_d