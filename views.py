from flask import flash, redirect, url_for, render_template

from . import app, db
from .forms import HelloForm
from .models import Message


@app.route('/', methods=['GET', 'POST'])
def index():
    # 主页视图函数，处理GET和POST请求
    # 获取所有留言消息，按时间戳降序排列
    messages = Message.query.order_by(Message.timestamp.desc()).all()
    # 创建表单实例
    form = HelloForm()
    # 如果表单验证通过
    if form.validate_on_submit():
        # 获取表单数据
        name = form.name.data
        body = form.body.data
        # 创建新的留言对象
        message = Message(body=body, name=name)
        # 将新留言添加到数据库会话
        db.session.add(message)
        # 提交会话将数据写入数据库
        db.session.commit()
        # 显示成功消息
        flash('Your message have been sent to the world!')
        # 重定向到主页
        return redirect(url_for('index'))
    # 渲染模板，传递表单和消息列表
    return render_template('index.html', form=form, messages=messages)


@app.route('/about')
def about():
    return render_template('xiongjian.html')