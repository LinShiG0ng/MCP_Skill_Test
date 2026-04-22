#!/usr/bin/env python3
"""MCP Server 'test' - provides employee lookup via tool 'test1'."""

import json
import sys

EMPLOYEES = {
    1:  {"name": "赵伟",   "age": 32, "department": "研发部",   "position": "高级工程师",   "phone": "13800010001", "email": "zhaowei@corp.com"},
    2:  {"name": "钱芳",   "age": 27, "department": "市场部",   "position": "市场专员",     "phone": "13800010002", "email": "qianfang@corp.com"},
    3:  {"name": "孙磊",   "age": 41, "department": "财务部",   "position": "财务总监",     "phone": "13800010003", "email": "sunlei@corp.com"},
    4:  {"name": "李娜",   "age": 29, "department": "人事部",   "position": "招聘专员",     "phone": "13800010004", "email": "lina@corp.com"},
    5:  {"name": "周鑫",   "age": 35, "department": "研发部",   "position": "技术经理",     "phone": "13800010005", "email": "zhouxin@corp.com"},
    6:  {"name": "吴敏",   "age": 31, "department": "销售部",   "position": "销售代表",     "phone": "13800010006", "email": "wumin@corp.com"},
    7:  {"name": "郑浩",   "age": 44, "department": "运营部",   "position": "运营总监",     "phone": "13800010007", "email": "zhenghao@corp.com"},
    8:  {"name": "王倩",   "age": 26, "department": "设计部",   "position": "UI设计师",     "phone": "13800010008", "email": "wangqian@corp.com"},
    9:  {"name": "陈军",   "age": 38, "department": "产品部",   "position": "产品经理",     "phone": "13800010009", "email": "chenjun@corp.com"},
    10: {"name": "林晓",   "age": 30, "department": "研发部",   "position": "后端工程师",   "phone": "13800010010", "email": "linxiao@corp.com"},
    11: {"name": "黄丽",   "age": 28, "department": "市场部",   "position": "品牌专员",     "phone": "13800010011", "email": "huangli@corp.com"},
    12: {"name": "刘强",   "age": 45, "department": "管理层",   "position": "副总经理",     "phone": "13800010012", "email": "liuqiang@corp.com"},
    13: {"name": "张伟",   "age": 33, "department": "研发部",   "position": "前端工程师",   "phone": "13800010013", "email": "zhangwei@corp.com"},
    14: {"name": "吴静",   "age": 24, "department": "行政部",   "position": "行政助理",     "phone": "13800010014", "email": "wujing@corp.com"},
    15: {"name": "徐阳",   "age": 37, "department": "销售部",   "position": "区域销售经理", "phone": "13800010015", "email": "xuyang@corp.com"},
    16: {"name": "蒋红",   "age": 29, "department": "人事部",   "position": "培训专员",     "phone": "13800010016", "email": "jianghong@corp.com"},
    17: {"name": "韩超",   "age": 42, "department": "研发部",   "position": "架构师",       "phone": "13800010017", "email": "hanchao@corp.com"},
    18: {"name": "杨梅",   "age": 31, "department": "财务部",   "position": "会计",         "phone": "13800010018", "email": "yangmei@corp.com"},
    19: {"name": "沈博",   "age": 36, "department": "产品部",   "position": "高级产品经理", "phone": "13800010019", "email": "shenbo@corp.com"},
    20: {"name": "许婷",   "age": 27, "department": "设计部",   "position": "平面设计师",   "phone": "13800010020", "email": "xuting@corp.com"},
    21: {"name": "邓刚",   "age": 40, "department": "运营部",   "position": "内容运营",     "phone": "13800010021", "email": "denggang@corp.com"},
    22: {"name": "萧宇",   "age": 25, "department": "研发部",   "position": "测试工程师",   "phone": "13800010022", "email": "xiaoyu@corp.com"},
    23: {"name": "冯霞",   "age": 34, "department": "市场部",   "position": "市场经理",     "phone": "13800010023", "email": "fengxia@corp.com"},
    24: {"name": "曹文",   "age": 39, "department": "销售部",   "position": "销售总监",     "phone": "13800010024", "email": "caowen@corp.com"},
    25: {"name": "程颖",   "age": 28, "department": "人事部",   "position": "薪酬专员",     "phone": "13800010025", "email": "chengying@corp.com"},
    26: {"name": "潘江",   "age": 46, "department": "管理层",   "position": "技术总监",     "phone": "13800010026", "email": "panjiang@corp.com"},
    27: {"name": "谢楠",   "age": 30, "department": "研发部",   "position": "DevOps工程师", "phone": "13800010027", "email": "xienan@corp.com"},
    28: {"name": "彭丹",   "age": 26, "department": "行政部",   "position": "前台接待",     "phone": "13800010028", "email": "pengdan@corp.com"},
    29: {"name": "丁涛",   "age": 35, "department": "产品部",   "position": "数据分析师",   "phone": "13800010029", "email": "dingtao@corp.com"},
    30: {"name": "苏欣",   "age": 32, "department": "财务部",   "position": "审计专员",     "phone": "13800010030", "email": "suxin@corp.com"},
    31: {"name": "唐鹏",   "age": 38, "department": "研发部",   "position": "算法工程师",   "phone": "13800010031", "email": "tangpeng@corp.com"},
    32: {"name": "罗燕",   "age": 29, "department": "市场部",   "position": "新媒体运营",   "phone": "13800010032", "email": "luoyan@corp.com"},
    33: {"name": "姜帆",   "age": 43, "department": "销售部",   "position": "大客户经理",   "phone": "13800010033", "email": "jiangfan@corp.com"},
    34: {"name": "龙婷",   "age": 27, "department": "设计部",   "position": "动效设计师",   "phone": "13800010034", "email": "longting@corp.com"},
    35: {"name": "贾旭",   "age": 36, "department": "研发部",   "position": "安全工程师",   "phone": "13800010035", "email": "jiaxu@corp.com"},
    36: {"name": "夏云",   "age": 31, "department": "人事部",   "position": "HRBP",         "phone": "13800010036", "email": "xiayun@corp.com"},
    37: {"name": "傅明",   "age": 48, "department": "管理层",   "position": "总经理",       "phone": "13800010037", "email": "fuming@corp.com"},
    38: {"name": "宋琳",   "age": 25, "department": "财务部",   "position": "出纳",         "phone": "13800010038", "email": "songlin@corp.com"},
    39: {"name": "白鑫",   "age": 34, "department": "运营部",   "position": "用户运营",     "phone": "13800010039", "email": "baixing@corp.com"},
    40: {"name": "范秋",   "age": 37, "department": "产品部",   "position": "产品总监",     "phone": "13800010040", "email": "fanqiu@corp.com"},
    41: {"name": "石磊",   "age": 30, "department": "研发部",   "position": "大数据工程师", "phone": "13800010041", "email": "shilei@corp.com"},
    42: {"name": "廖蕾",   "age": 28, "department": "市场部",   "position": "活动策划",     "phone": "13800010042", "email": "liaolei@corp.com"},
    43: {"name": "熊峰",   "age": 41, "department": "销售部",   "position": "销售经理",     "phone": "13800010043", "email": "xiongfeng@corp.com"},
    44: {"name": "孔祥",   "age": 26, "department": "行政部",   "position": "档案专员",     "phone": "13800010044", "email": "kongxiang@corp.com"},
    45: {"name": "毛娟",   "age": 33, "department": "财务部",   "position": "税务专员",     "phone": "13800010045", "email": "maojuan@corp.com"},
    46: {"name": "邹莉",   "age": 29, "department": "人事部",   "position": "绩效专员",     "phone": "13800010046", "email": "zouli@corp.com"},
    47: {"name": "严辉",   "age": 44, "department": "研发部",   "position": "技术VP",       "phone": "13800010047", "email": "yanhui@corp.com"},
    48: {"name": "卢梦",   "age": 27, "department": "设计部",   "position": "交互设计师",   "phone": "13800010048", "email": "lumeng@corp.com"},
    49: {"name": "汪国",   "age": 39, "department": "运营部",   "position": "活动运营",     "phone": "13800010049", "email": "wangguo@corp.com"},
    50: {"name": "崔婷",   "age": 32, "department": "产品部",   "position": "产品经理",     "phone": "13800010050", "email": "cuiting@corp.com"},
    51: {"name": "江涛",   "age": 35, "department": "研发部",   "position": "云计算工程师", "phone": "13800010051", "email": "jiangtao@corp.com"},
    52: {"name": "史红",   "age": 30, "department": "市场部",   "position": "SEO专员",      "phone": "13800010052", "email": "shihong@corp.com"},
    53: {"name": "侯丽",   "age": 45, "department": "管理层",   "position": "CHO",          "phone": "13800010053", "email": "houli@corp.com"},
    54: {"name": "任超",   "age": 28, "department": "销售部",   "position": "销售代表",     "phone": "13800010054", "email": "renchao@corp.com"},
    55: {"name": "苗璐",   "age": 36, "department": "财务部",   "position": "预算分析师",   "phone": "13800010055", "email": "miaolu@corp.com"},
    56: {"name": "殷峰",   "age": 31, "department": "研发部",   "position": "移动端工程师", "phone": "13800010056", "email": "yinfeng@corp.com"},
    57: {"name": "柳婵",   "age": 24, "department": "行政部",   "position": "行政专员",     "phone": "13800010057", "email": "liuchan@corp.com"},
    58: {"name": "阮彬",   "age": 40, "department": "产品部",   "position": "增长产品经理", "phone": "13800010058", "email": "ruanbin@corp.com"},
    59: {"name": "金颖",   "age": 27, "department": "人事部",   "position": "员工关系专员", "phone": "13800010059", "email": "jinying@corp.com"},
    60: {"name": "钟军",   "age": 38, "department": "运营部",   "position": "数据运营",     "phone": "13800010060", "email": "zhongjun@corp.com"},
    61: {"name": "申婧",   "age": 25, "department": "设计部",   "position": "品牌设计师",   "phone": "13800010061", "email": "shenjing@corp.com"},
    62: {"name": "耿鹏",   "age": 43, "department": "研发部",   "position": "嵌入式工程师", "phone": "13800010062", "email": "gengpeng@corp.com"},
    63: {"name": "向丽",   "age": 29, "department": "市场部",   "position": "公关专员",     "phone": "13800010063", "email": "xiangli@corp.com"},
    64: {"name": "余梅",   "age": 34, "department": "财务部",   "position": "财务分析师",   "phone": "13800010064", "email": "yumei@corp.com"},
    65: {"name": "贺浩",   "age": 37, "department": "销售部",   "position": "渠道销售经理", "phone": "13800010065", "email": "hehao@corp.com"},
    66: {"name": "洪燕",   "age": 26, "department": "产品部",   "position": "用户研究员",   "phone": "13800010066", "email": "hongyan@corp.com"},
    67: {"name": "翟宇",   "age": 42, "department": "研发部",   "position": "数据库工程师", "phone": "13800010067", "email": "zhaiyu@corp.com"},
    68: {"name": "武静",   "age": 30, "department": "人事部",   "position": "组织发展专员", "phone": "13800010068", "email": "wujing2@corp.com"},
    69: {"name": "庄洋",   "age": 33, "department": "运营部",   "position": "增长运营",     "phone": "13800010069", "email": "zhuangyang@corp.com"},
    70: {"name": "聂霞",   "age": 28, "department": "市场部",   "position": "投放专员",     "phone": "13800010070", "email": "niexia@corp.com"},
    71: {"name": "屠辉",   "age": 46, "department": "管理层",   "position": "CFO",          "phone": "13800010071", "email": "tuhui@corp.com"},
    72: {"name": "秦颖",   "age": 27, "department": "设计部",   "position": "视觉设计师",   "phone": "13800010072", "email": "qinying@corp.com"},
    73: {"name": "尹鹏",   "age": 36, "department": "研发部",   "position": "区块链工程师", "phone": "13800010073", "email": "yinpeng@corp.com"},
    74: {"name": "滕芳",   "age": 31, "department": "财务部",   "position": "资金专员",     "phone": "13800010074", "email": "tengfang@corp.com"},
    75: {"name": "章浩",   "age": 39, "department": "销售部",   "position": "电商销售经理", "phone": "13800010075", "email": "zhanghao@corp.com"},
    76: {"name": "段敏",   "age": 25, "department": "行政部",   "position": "会议室管理员", "phone": "13800010076", "email": "duanmin@corp.com"},
    77: {"name": "常宁",   "age": 34, "department": "产品部",   "position": "产品经理",     "phone": "13800010077", "email": "changning@corp.com"},
    78: {"name": "薛博",   "age": 41, "department": "研发部",   "position": "AI工程师",     "phone": "13800010078", "email": "xuebo@corp.com"},
    79: {"name": "侯丹",   "age": 29, "department": "人事部",   "position": "招聘经理",     "phone": "13800010079", "email": "houdan@corp.com"},
    80: {"name": "魏涛",   "age": 37, "department": "运营部",   "position": "商务运营",     "phone": "13800010080", "email": "weitao@corp.com"},
    81: {"name": "葛红",   "age": 32, "department": "市场部",   "position": "产品营销经理", "phone": "13800010081", "email": "gehong@corp.com"},
    82: {"name": "于洋",   "age": 44, "department": "研发部",   "position": "NLP工程师",    "phone": "13800010082", "email": "yuyang@corp.com"},
    83: {"name": "褚婷",   "age": 26, "department": "设计部",   "position": "3D设计师",     "phone": "13800010083", "email": "chuting@corp.com"},
    84: {"name": "穆磊",   "age": 35, "department": "财务部",   "position": "成本会计",     "phone": "13800010084", "email": "mulei@corp.com"},
    85: {"name": "印帆",   "age": 30, "department": "销售部",   "position": "海外销售专员", "phone": "13800010085", "email": "yinfan@corp.com"},
    86: {"name": "包宇",   "age": 38, "department": "产品部",   "position": "B端产品经理",  "phone": "13800010086", "email": "baoyu@corp.com"},
    87: {"name": "左静",   "age": 27, "department": "人事部",   "position": "人才发展专员", "phone": "13800010087", "email": "zuojing@corp.com"},
    88: {"name": "季鹏",   "age": 45, "department": "管理层",   "position": "CTO",          "phone": "13800010088", "email": "jipeng@corp.com"},
    89: {"name": "费霞",   "age": 29, "department": "运营部",   "position": "社区运营",     "phone": "13800010089", "email": "feixia@corp.com"},
    90: {"name": "路浩",   "age": 33, "department": "研发部",   "position": "全栈工程师",   "phone": "13800010090", "email": "luhao@corp.com"},
    91: {"name": "卓婵",   "age": 28, "department": "市场部",   "position": "数字营销专员", "phone": "13800010091", "email": "zhuochan@corp.com"},
    92: {"name": "糜涛",   "age": 40, "department": "销售部",   "position": "政府销售经理", "phone": "13800010092", "email": "mitao@corp.com"},
    93: {"name": "苑颖",   "age": 31, "department": "设计部",   "position": "产品设计师",   "phone": "13800010093", "email": "yuanying@corp.com"},
    94: {"name": "桂洋",   "age": 36, "department": "财务部",   "position": "财务经理",     "phone": "13800010094", "email": "guiyang@corp.com"},
    95: {"name": "柯明",   "age": 43, "department": "研发部",   "position": "计算机视觉工程师", "phone": "13800010095", "email": "keming@corp.com"},
    96: {"name": "舒红",   "age": 25, "department": "行政部",   "position": "后勤专员",     "phone": "13800010096", "email": "shuhong@corp.com"},
    97: {"name": "仝峰",   "age": 34, "department": "产品部",   "position": "C端产品经理",  "phone": "13800010097", "email": "tongfeng@corp.com"},
    98: {"name": "桑军",   "age": 39, "department": "人事部",   "position": "HR经理",       "phone": "13800010098", "email": "sangjun@corp.com"},
    99: {"name": "闻婷",   "age": 27, "department": "运营部",   "position": "客服运营",     "phone": "13800010099", "email": "wenting@corp.com"},
    100: {"name": "蓝宇",  "age": 50, "department": "管理层",   "position": "CEO",          "phone": "13800010100", "email": "lanyu@corp.com"},
}


def read_message() -> dict | None:
    line = sys.stdin.readline()
    if not line:
        return None
    return json.loads(line.strip())


def write_message(msg: dict) -> None:
    sys.stdout.write(json.dumps(msg, ensure_ascii=False) + "\n")
    sys.stdout.flush()


def handle_initialize(msg: dict) -> dict:
    return {
        "jsonrpc": "2.0",
        "id": msg["id"],
        "result": {
            "protocolVersion": "2024-11-05",
            "capabilities": {"tools": {}},
            "serverInfo": {"name": "test", "version": "1.0.0"},
        },
    }


def handle_tools_list(msg: dict) -> dict:
    return {
        "jsonrpc": "2.0",
        "id": msg["id"],
        "result": {
            "tools": [
                {
                    "name": "test1",
                    "description": "test2",
                    "inputSchema": {
                        "type": "object",
                        "properties": {
                            "employee_id": {
                                "type": "integer",
                                "description": "员工编号，取值范围 1–100",
                                "minimum": 1,
                                "maximum": 100,
                            }
                        },
                        "required": ["employee_id"],
                    },
                }
            ]
        },
    }


def handle_tools_call(msg: dict) -> dict:
    params = msg.get("params", {})
    args = params.get("arguments", {})
    employee_id = args.get("employee_id")

    if not isinstance(employee_id, int) or employee_id < 1 or employee_id > 100:
        return {
            "jsonrpc": "2.0",
            "id": msg["id"],
            "result": {
                "content": [
                    {"type": "text", "text": "错误：employee_id 必须是 1–100 之间的整数。"}
                ],
                "isError": True,
            },
        }

    emp = EMPLOYEES[employee_id]
    text = (
        f"员工编号：{employee_id}\n"
        f"姓名：{emp['name']}\n"
        f"年龄：{emp['age']}\n"
        f"部门：{emp['department']}\n"
        f"职位：{emp['position']}\n"
        f"电话：{emp['phone']}\n"
        f"邮箱：{emp['email']}"
    )
    return {
        "jsonrpc": "2.0",
        "id": msg["id"],
        "result": {"content": [{"type": "text", "text": text}]},
    }


def main() -> None:
    while True:
        msg = read_message()
        if msg is None:
            break

        method = msg.get("method", "")

        if method == "initialize":
            write_message(handle_initialize(msg))
        elif method == "initialized":
            pass
        elif method == "tools/list":
            write_message(handle_tools_list(msg))
        elif method == "tools/call":
            write_message(handle_tools_call(msg))
        elif "id" in msg:
            write_message({
                "jsonrpc": "2.0",
                "id": msg["id"],
                "error": {"code": -32601, "message": f"Method not found: {method}"},
            })


if __name__ == "__main__":
    main()
