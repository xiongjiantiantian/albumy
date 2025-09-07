

from datetime import datetime

from sayhello import db


class Message(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    #id主键
    name = db.Column(db.String(20))
    #姓名
    body = db.Column(db.String(200))
    #身体部分
    timestamp = db.Column(db.DateTime, default=datetime.utcnow, index=True)
    #时间戳