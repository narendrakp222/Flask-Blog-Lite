from flask import Flask,render_template
from flask_sqlalchemy import SQLAlchemy
from  flask_migrate import Migrate
from datetime import datetime,timezone

app=Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI']="sqlite:///posts.db"
app.secret_key="23423423434"
db=SQLAlchemy(app)

migrate=Migrate(app,db)

class Post(db.Model):
    id=db.Column(db.Integer,primary_key=True)
    title=db.Column(db.String(150),nullable=False)
    body=db.Column(db.Text,nullable=False)
    created_at=db.Column(db.Datetime,nullable=False,default=datetime.now(timezone.utcnow))


@app.route('/')
def home():
    return render_template("index.html")

@app.route('/New Post')
def new_post():
    return  render_template('new_post.html')
@app.route('/post_detail')
def post_detail():
    return render_template('post_detail.html');

if __name__ == '__main__':
    app.run(debug=True)