import config
from mentor_check import working,checking
from agent import dachu,yyshi,whjia,dpjia,mentor
from working_flow import working_flow
from to_doc import to_doc
import json
import sys
from log import setup_logger

#配置日志保存地址
log_dir_name=config.logger_filename
# 初始化日志
logger = setup_logger(log_dir_name)
prompt = input("请输入您的创新菜品构思:")
#输入提示词，智能体开始工作
is_working,angent_need=working(prompt,logger)
if is_working:
    logger.debug("进入工作流")
    json_dachu,json_yyshi,json_whjia,json_dpjia=working_flow(prompt,logger)
    is_modify, agent_need,description=checking(json.dumps(json_dachu)+json.dumps(json_yyshi)+json.dumps(json_whjia)+json.dumps(json_dpjia),logger)
    if not is_modify:
        logger.debug("终稿审核通过，正在保存文件")
        to_doc(json_dachu, json_yyshi, json_whjia, json_dpjia,logger)

    else:
        while is_modify:
            logger.debug("终稿审核未通过，正在修改")
            if agent_need in config.map_agent:
                map_json={
            "大厨":json_dachu,
            "营养家":json_yyshi,
            "文化家":json_whjia,
            "点评家":json_dpjia
            }
                map_json[agent_need]=config.map_agent[agent_need](json.dumps(json_dachu)+json.dumps(json_yyshi)+json.dumps(json_whjia)+json.dumps(json_dpjia)+description)
                is_modify, agent_need,description=checking(json.dumps(json_dachu)+json.dumps(json_yyshi)+json.dumps(json_whjia)+json.dumps(json_dpjia),logger)
            else:
                logger.debug("智能体输出过程存在问题，需要调试后重试")
                sys.exit(1)  
        to_doc(json_dachu, json_yyshi, json_whjia, json_dpjia,logger)

else:
    if angent_need in config.map_agent:
        config.map_agent[angent_need](prompt) 
        logger.debug("您的问题不涉及乳制品菜品创新，请重新提问")
    else:
        logger.debug("您的问题不涉及乳制品菜品创新且智能体可能抽风，需要调试后重试")
        sys.exit(1) 
    print("")


