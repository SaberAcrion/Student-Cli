from save import *
from db import *
from config.tb_fields import *
import re


def format_select_student(row) -> str:
    """
    不把格式化放在select_student
    分层设计
    此处复杂度不高,不用过度分层
    """
    return f'''{row[0]},{row[1]},{row[2]},{row[3].strftime('%Y-%m-%d')},{row[4]},{row[5]}
'''


def user_input() -> list[tuple]:
    data = []
    for field, config in STUDENT_RE.items():
        while True:
            value = input(config['prompt']).strip()

            if "pattern" in config:
                if not re.fullmatch(config['pattern'], value):
                    print(config['error'])
                    continue

            if "enum" in config:
                if value not in config["enum"]:
                    print(config["error"])
                    continue

            value = TABLE_SCHEMA['tb_student']['types'][field](value)

            data.append(value)

            break
    print(f'输入完成: {data}')
    return [tuple(data)]


def insert_student(conn: pymysql.Connection) -> None:
    print('---------添加学生---------')
    insert_many(
        conn=conn, # conn=get_connection()和conn=conn(显式传递前)都是不当
        table='tb_student',
        data=user_input(),
    )


def select_student(conn: pymysql.Connection) -> None:
    print('---------查询学生---------')
    select_name = input('输入查询学生姓名(严格查询): ').strip()
    sql = f"""SELECT *
             FROM tb_student 
             WHERE stu_name = %s;
    """
    with conn.cursor() as cursor:
        affected_rows = cursor.execute(sql, (select_name,))
        print(f'成功查询到{affected_rows}条')

        for row in cursor.fetchall():
            print(format_select_student(row).strip())


def update_student(conn: pymysql.Connection) -> None:
    print('---------更新信息---------')
    print('请输入学号(不可更新)和其他信息')
    update_input = list(user_input()[0])
    update_id = update_input[0]
    update_data = update_input[1:]

    sql = """
    UPDATE tb_student
    SET stu_name = %s,
        stu_sex = %s,
        stu_birth = %s,
        stu_addr = %s,
        col_id = %s
    WHERE stu_id = %s
    """
    placeholder = update_data + [update_id]
    with conn.cursor() as cursor:
        affected_rows = cursor.execute(sql, placeholder)
        if affected_rows == 1:
            print('更新成功')
        if affected_rows == 0:
            print('学生不存在或信息重复')
    conn.commit()
def delete_student(conn: pymysql.Connection) -> None:
    print('---------删除学生---------')
    delete_id= int(input('输入删除学生ID: ').strip())
    sql = """DELETE 
    FROM tb_student
    WHERE stu_id = %s
    """

    with conn.cursor() as cursor:
        affected_rows = cursor.execute(sql, (delete_id,))
        if affected_rows == 1:
            print('删除成功')
    conn.commit()





