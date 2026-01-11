
import os

SECRET_KEY = ";k3h:&4\x0b*P'3?G^^[=`NAFZ+"

FB_APP_ID = 1200420960103822


...

basedir = os.path.abspath(os.path.dirname(__file__))
SQLALCHEMY_DATABASE_URI = 'sqlite:///' + os.path.join(basedir, 'app.db')