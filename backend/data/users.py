import sqlalchemy
from flask_login import UserMixin
from sqlalchemy.orm import relationship
from .db_session import SqlAlchemyBase
from werkzeug.security import check_password_hash, generate_hash

class Users(SqlAlchemyBase, UserMixin):
    __tablename__ = "users"

    id = sqlalchemy.Column(sqlalchemy.Integer, autoincrement=True, primary_key = True)
    username = sqlalchemy.Column(sqlalchemy.String(50), nullable=False)
    hash_password = sqlalchemy.Column(sqlalchemy.String(256), nullable=False)

    def set_password(self, password):
        self.hash_password = generate_hash(password)

    def check_password(self, password):
        return check_password_hash(self.hash_password, password)

