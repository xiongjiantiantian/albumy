

from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField, TextAreaField
from wtforms.validators import DataRequired, Length


class HelloForm(FlaskForm):
    # 定义表单字段：姓名输入框，消息文本域和提交按钮
    # 姓名字段，要求必填且长度在1-20个字符之间
    name = StringField('Name', validators=[DataRequired(), Length(1, 20)])
    # 消息内容字段，要求必填且长度在1-200个字符之间
    body = TextAreaField('Message', validators=[DataRequired(), Length(1, 200)])
    # 表单提交按钮
    submit = SubmitField()

