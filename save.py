from db import *
from loader.csv_loader import *
from config.tb_fields import *


def insert_many(
        conn: pymysql.Connection,
        table: str,
        data: list[tuple]
):
    try:
        fields = TABLE_SCHEMA[table]['fields']
        columns = ', '.join(fields)
        placeholder = ', '.join(["%s"] * len(fields))

        sql = f"""
        INSERT INTO {table} 
        ({columns})
        VALUES ({placeholder})
        """

        with conn.cursor() as cursor:
            affected_rows = cursor.executemany(sql, data)
        conn.commit()
        print(f'Inserted success'
              f' {affected_rows} rows')

    except pymysql.MySQLError as e:
        conn.rollback()
        print(f'Fail:{e}')

