from config.tb_fields import *
import json

def load_json(file_path: str, table: str) -> list[tuple] | None:

    try:
        fields = TABLE_SCHEMA[table]['fields']
        types = TABLE_SCHEMA[table]['types']
        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
            print(
                f"Get data successfully.\n"
                f"Amount: {len(data)}\n"
                f"Example: {tuple(data[0].values())}"
            )
        return [
            tuple(
                types[field](element[field])
                for field in fields
            )
            for element in data
        ]

    except (FileNotFoundError, json.JSONDecodeError, KeyError) as e:
        print(e)
        return None



"""
原代码没有抽象重复逻辑
def college_load(file_path: str) -> list[tuple[str, str]] | None:

    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        return [(
            college['col_name'],
            college['col_intro'])
            for college in data]
    except (FileNotFoundError, json.JSONDecodeError, KeyError) as e:
        print(f'{e}')
        return None

def student_load(file_path: str) -> list[tuple[str, str, str, str, str, str]] | None:
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        return [(
            student['stu_id'],
            student['stu_name'],
            student['stu_sex'],
            student['stu_birth'],
            student['stu_addr'],
            student['col_id'])
            for student in data]
    except (FileNotFoundError, json.JSONDecodeError, KeyError) as e:
        print(f'{e}')
        return None

def teacher_load(file_path: str) -> list[tuple[str, str, str, str]] | None:
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        return [(
            teacher['tea_id'],
            teacher['tea_name'],
            teacher['tea_title'],
            teacher['col_id'])
            for teacher in data]
    except (FileNotFoundError, json.JSONDecodeError, KeyError) as e:
        print(f'{e}')
        return None

def course_load(file_path: str) -> list[tuple[str, str, str, str]] | None:
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        return [(
            course['cou_id'],
            course['cou_name'],
            course['cou_credit'],
            course['tea_id'])
            for course in data]
    except (FileNotFoundError, json.JSONDecodeError, KeyError) as e:
        print(f'{e}')
        return None
"""

