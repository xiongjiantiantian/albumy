import os
import sys

# sqlite URI compatible
WIN = sys.platform.startswith('win')
if WIN:
    prefix = 'sqlite:///'
else:
    prefix = 'sqlite:////'


# 使用局部定义的app_root_path代替从app对象获取
app_root_path = os.path.dirname(os.path.abspath(__file__))
dev_db = prefix + os.path.join(app_root_path, 'data.db')

SECRET_KEY = os.getenv('SECRET_KEY', 'secret string')
SQLALCHEMY_TRACK_MODIFICATIONS = False
SQLALCHEMY_DATABASE_URI = os.getenv('DATABASE_URI', dev_db)
# 开启调试模式，以便看到详细错误信息
DEBUG = True