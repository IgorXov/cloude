import sqlalchemy


from .db_session import SqlAlchemyBase

class Files(SqlAlchemyBase):
    __tablename__ = "files"

    id = sqlalchemy.Column(sqlalchemy.Integer, autoincrement=True, primary_key=True)
    file_name = sqlalchemy.Column(sqlalchemy.String(128), nullable=False)
    file_path = sqlalchemy.Column(sqlalchemy.String(256), nullable=False)
    date_add = sqlalchemy.Column(sqlalchemy.Date, nullable=False)
    change_file = sqlalchemy.Column(sqlalchemy.Date, nullable=False)
    format_file = sqlalchemy.Column(sqlalchemy.String(16), nullable=False)

    