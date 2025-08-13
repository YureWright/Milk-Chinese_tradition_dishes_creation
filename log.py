import config
import os
import logging
from datetime import datetime
def setup_logger(log_dir_name):
    """配置日志系统，记录到文件和控制台"""
    log_dir = log_dir_name
    os.makedirs(log_dir, exist_ok=True)
    log_filename = f"{log_dir}/程序运行日志_{datetime.now().strftime('%Y%m%d%H%M')}.log"
    
    formatter = logging.Formatter(
        '%(asctime)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    
    logger = logging.getLogger()
    logger.setLevel(logging.DEBUG)
    
    # 控制台处理器（INFO及以上）
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)
    console_handler.setFormatter(formatter)
    
    # 文件处理器（DEBUG及以上）
    file_handler = logging.FileHandler(log_filename, encoding='utf-8')
    file_handler.setLevel(logging.DEBUG)
    file_handler.setFormatter(formatter)
    
    logger.addHandler(console_handler)
    logger.addHandler(file_handler)
    
    return logger