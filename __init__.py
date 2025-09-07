
from flask import Flask
from flask_sqlalchemy import SQLAlchemy

from flask import Flask
from flask_sqlalchemy import SQLAlchemy


# 创建Flask应用实例
app = Flask('sayhello')
# 从settings.py文件加载配置
app.config.from_pyfile('settings.py')
# 设置Jinja2模板引擎的配置，使块标签和变量标签前的空白符被自动移除
app.jinja_env.trim_blocks = True
app.jinja_env.lstrip_blocks = True

# 创建SQLAlchemy数据库实例并与Flask应用关联
db = SQLAlchemy(app)


def init_db():
    with app.app_context():
        db.create_all()
        print('Database tables created successfully!')

# 确保在应用实例创建后再导入视图和命令
import sayhello.views
import sayhello.commands
import sayhello.errors

# 初始化数据库
init_db()