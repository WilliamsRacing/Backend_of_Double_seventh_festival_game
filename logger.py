import logging
from logging.handlers import RotatingFileHandler
import os

# 创建logs目录（如果不存在）
if not os.path.exists('logs'):
    os.makedirs('logs')

# 创建logger对象
logger = logging.getLogger('7xi')
logger.setLevel(logging.DEBUG)

# 创建一个按大小轮转的文件处理器
file_handler = RotatingFileHandler(
    'logs/app.log',          # 日志文件路径
    maxBytes=10*1024*1024,   # 每个日志文件最大10MB
    backupCount=5,           # 保留5个备份文件
    encoding='utf-8'         # 使用utf-8编码
)

# 创建一个控制台处理器
console_handler = logging.StreamHandler()

# 设置日志格式
formatter = logging.Formatter(
    '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
file_handler.setFormatter(formatter)
console_handler.setFormatter(formatter)

# 添加处理器到logger
logger.addHandler(file_handler)
logger.addHandler(console_handler)