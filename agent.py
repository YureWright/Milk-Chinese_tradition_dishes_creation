import os
from http import HTTPStatus
from dashscope import Application
import config 

##智能体设置

def dachu(prompt):
    response = Application.call(
        api_key=config.api_key,
        app_id=config.app_id_dc,
        prompt=prompt)

    if response.status_code != HTTPStatus.OK:
        print(f'request_id={response.request_id}')
        print(f'code={response.status_code}')
        print(f'message={response.message}')
        print(f'请参考文档：https://help.aliyun.com/zh/model-studio/developer-reference/error-code')
    else:
        print(response.output.text)
    return response.output.text


def yyshi(prompt):
    response = Application.call(
        api_key=config.api_key,
        app_id=config.app_id_yys,
        prompt=prompt)

    if response.status_code != HTTPStatus.OK:
        print(f'request_id={response.request_id}')
        print(f'code={response.status_code}')
        print(f'message={response.message}')
        print(f'请参考文档：https://help.aliyun.com/zh/model-studio/developer-reference/error-code')
    else:
        print(response.output.text)
    return response.output.text
    

def whjia(prompt):
    response = Application.call(
        api_key=config.api_key,
        app_id=config.app_id_whj,
        prompt=prompt)

    if response.status_code != HTTPStatus.OK:
        print(f'request_id={response.request_id}')
        print(f'code={response.status_code}')
        print(f'message={response.message}')
        print(f'请参考文档：https://help.aliyun.com/zh/model-studio/developer-reference/error-code')
    else:
        print(response.output.text)
    return response.output.text
  

def dpjia(prompt):
    response = Application.call(
        api_key=config.api_key,
        app_id=config.app_id_dpj,
        prompt=prompt)

    if response.status_code != HTTPStatus.OK:
        print(f'request_id={response.request_id}')
        print(f'code={response.status_code}')
        print(f'message={response.message}')
        print(f'请参考文档：https://help.aliyun.com/zh/model-studio/developer-reference/error-code')
    else:
        print(response.output.text)
    return response.output.text
    

def mentor(prompt):
    response = Application.call(
        api_key=config.api_key,
        app_id=config.app_id_mt,
        prompt=prompt)

    if response.status_code != HTTPStatus.OK:
        print(f'request_id={response.request_id}')
        print(f'code={response.status_code}')
        print(f'message={response.message}')
        print(f'请参考文档：https://help.aliyun.com/zh/model-studio/developer-reference/error-code')
    else:
        print(response.output.text)
    return response.output.text


    
