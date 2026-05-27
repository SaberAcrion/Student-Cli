from db import *
from services.student import *

def menu():
    """
    应该避免让函数自己找conn
    让conn作为'显式依赖参数'
    conn对于函数来说是外部资源而不是内部流通的
    """
    conn = get_connection()
    print(f'成功连接到DB')
    while True:
        print("---------Student Manager---------")
        print('1.添加学生')
        print('2.查询学生')
        print('3.更新学生')
        print('4.删除学生')
        print('5.退出')

        choice = input("输入你的选择: ").strip()
        try:
            if choice == "1":
                insert_student(conn)
            elif choice == "2":
                select_student(conn)
            elif choice == "3":
                update_student(conn)
            elif choice == "4":
                delete_student(conn)
            elif choice == "5":
                break
            else:
                print('选择错误')

        except Exception as e:
            print(e)


if __name__ == '__main__':
    menu()