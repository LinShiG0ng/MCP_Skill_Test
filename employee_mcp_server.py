#!/usr/bin/env python3
"""Employee information MCP server."""

import random
import json
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("employee-info")

# Seed for reproducible random data
random.seed(42)

FIRST_NAMES = [
    "伟", "芳", "娜", "秀英", "敏", "静", "丽", "强", "磊", "军",
    "洋", "勇", "艳", "杰", "娟", "涛", "明", "超", "秀兰", "霞",
    "平", "刚", "桂英", "华", "玲", "文", "婷", "辉", "建国", "亮",
]

LAST_NAMES = [
    "王", "李", "张", "刘", "陈", "杨", "赵", "黄", "周", "吴",
    "徐", "孙", "胡", "朱", "高", "林", "何", "郭", "马", "罗",
]

DEPARTMENTS = ["技术部", "产品部", "市场部", "人力资源部", "财务部", "运营部", "销售部", "法务部"]

POSITIONS = {
    "技术部": ["软件工程师", "高级工程师", "技术总监", "架构师", "测试工程师"],
    "产品部": ["产品经理", "高级产品经理", "产品总监", "用户研究员"],
    "市场部": ["市场专员", "市场经理", "品牌总监", "内容运营"],
    "人力资源部": ["HR专员", "HR经理", "招聘专员", "培训师"],
    "财务部": ["财务专员", "财务经理", "会计", "审计师"],
    "运营部": ["运营专员", "运营经理", "数据分析师", "增长运营"],
    "销售部": ["销售代表", "销售经理", "大客户经理", "销售总监"],
    "法务部": ["法务专员", "法务经理", "合规专员"],
}

CITIES = ["北京", "上海", "广州", "深圳", "杭州", "成都", "武汉", "南京", "西安", "重庆"]

EDUCATION_LEVELS = ["大专", "本科", "硕士", "博士"]


def _generate_phone() -> str:
    prefixes = ["138", "139", "151", "152", "158", "186", "187", "188", "189", "176"]
    return random.choice(prefixes) + "".join([str(random.randint(0, 9)) for _ in range(8)])


def _generate_email(name: str, employee_id: int) -> str:
    domains = ["company.com", "example.org", "tech.cn", "corp.net"]
    return f"emp{employee_id:03d}@{random.choice(domains)}"


def _generate_employees() -> dict[int, dict]:
    employees = {}
    for i in range(1, 101):
        last = random.choice(LAST_NAMES)
        first = random.choice(FIRST_NAMES)
        name = last + first
        dept = random.choice(DEPARTMENTS)
        position = random.choice(POSITIONS[dept])
        age = random.randint(22, 55)
        years = random.randint(1, min(age - 21, 20))
        salary = random.randint(8000, 80000)
        city = random.choice(CITIES)
        edu = random.choice(EDUCATION_LEVELS)

        employees[i] = {
            "employee_id": i,
            "name": name,
            "age": age,
            "gender": random.choice(["男", "女"]),
            "department": dept,
            "position": position,
            "years_of_service": years,
            "salary": salary,
            "city": city,
            "education": edu,
            "phone": _generate_phone(),
            "email": _generate_email(name, i),
        }
    return employees


EMPLOYEES: dict[int, dict] = _generate_employees()


@mcp.tool()
def get_employee_info(employee_id: int) -> str:
    """查询员工个人信息。

    Args:
        employee_id: 员工ID，范围 1-100

    Returns:
        员工的详细个人信息（JSON字符串）
    """
    if employee_id not in EMPLOYEES:
        return json.dumps(
            {"error": f"未找到ID为 {employee_id} 的员工，有效范围为 1-100"},
            ensure_ascii=False,
            indent=2,
        )

    emp = EMPLOYEES[employee_id]
    return json.dumps(emp, ensure_ascii=False, indent=2)


if __name__ == "__main__":
    mcp.run()
