import pymysql
import os


def get_connection() -> pymysql.Connection | None:

    db_password = os.getenv('DB_PASSWORD')

    if not db_password:
        print('DB_PASSWORD not set')

    try:
        conn = pymysql.connect(
            host='127.0.0.1',
            user='root',
            password=db_password,
            database='school'
        )

        return conn
    except pymysql.MySQLError as e:
        print(f'Fail:{e}')
        return None
