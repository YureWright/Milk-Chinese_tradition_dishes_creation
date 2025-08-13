from agent import dachu,yyshi,whjia,dpjia


#配置应用ID与api-key，需要从阿里云平台获取api-key
api_key="sk-xxx"#替换成你的api-key
app_id_dc='403726f22ee145faac27ee60606e008a'
app_id_yys="a408adef7c1b42b4ab69e2da38617df2"
app_id_whj="fc928d3b97834b34b7401c486f109ac1"
app_id_dpj="728dd693de09445ab403d4dbcac086f5"
app_id_mt="fd1b35ea4cc645938a62a9c9e06de478"

#配置输出地址
img_file ="测试地址\\图片地址"
output_file= "测试地址\\输出地址"
logger_filename="测试地址\\日志地址"


#映射字典
map_agent={
        "大厨":dachu,
        "营养家":yyshi,
        "文化家":whjia,
        "点评家":dpjia
           }

