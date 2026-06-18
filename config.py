class Config:
    SECRET_KEY = "shop_secret"

    SQLALCHEMY_DATABASE_URI = "mysql+pymysql://root:123456@localhost/shop"

    SQLALCHEMY_TRACK_MODIFICATIONS = False