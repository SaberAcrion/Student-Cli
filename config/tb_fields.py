PROVINCES = [
    "北京",
    "天津",
    "上海",
    "重庆",
    "河北",
    "山西",
    "辽宁",
    "吉林",
    "黑龙江",
    "江苏",
    "浙江",
    "安徽",
    "福建",
    "江西",
    "山东",
    "河南",
    "湖北",
    "湖南",
    "广东",
    "海南",
    "四川",
    "贵州",
    "云南",
    "陕西",
    "甘肃",
    "青海",
    "台湾",
    "内蒙古",
    "广西",
    "西藏",
    "宁夏",
    "新疆",
    "香港",
    "澳门"
]

TABLE_SCHEMA = {

    "tb_college": {

        "fields": [
            "col_name",
            "col_intro",
        ],

        "types": {
            "col_name": str,
            "col_intro": str,
        }
    },

    "tb_student": {

        "fields": [
            "stu_id",
            "stu_name",
            "stu_sex",
            "stu_birth",
            "stu_addr",
            "col_id"
        ],

        "types": {
            "stu_id": int,
            "stu_name": str,
            "stu_sex": str,
            "stu_birth": str,
            "stu_addr": str,
            "col_id": int
        }
    },

    "tb_teacher": {

        "fields": [
            "tea_id",
            "tea_name",
            "tea_title",
            "col_id"
        ],

        "types": {
            "tea_id": int,
            "tea_name": str,
            "tea_title": str,
            "col_id": int
        }
    },

    "tb_course": {

        "fields": [
            "cou_id",
            "cou_name",
            "cou_credit",
            "tea_id"
        ],

        "types": {
            "cou_id": int,
            "cou_name": str,
            "cou_credit": int,
            "tea_id": int
        }
    }
}

STUDENT_RE = {

    "stu_id": {

        "prompt":
            "Student ID(2024XXXX): ",

        "pattern":
            r"2024\d{4}",

        "error":
            "Invalid Student ID"
    },

    "stu_name": {

        "prompt":
            "Student Name: ",

        "pattern":
            r'[\u4e00-\u9fff]+',

        "error":
            "Invalid Name"
    },

    "stu_sex": {

        "prompt":
            "Student Sex(male/female/other): ",

        "pattern":
            r"(male|female|other)",

        "error":
            "Invalid Sex"
    },

    "stu_birth": {

        "prompt":
            "Student Birth(YYYY-MM-DD): ",

        "pattern":
            r"\d{4}-\d{2}-\d{2}",

        "error":
            "Invalid Birth"
    },

    "stu_addr": {

        "prompt":
            "Student Address: ",

        "enum":
            PROVINCES,

        "error":
            "Invalid Address"
    },

    "col_id": {

        "prompt":
            "College ID: ",

        "pattern":
            r"\d+",

        "error":
            "Invalid College ID"
    }
}

