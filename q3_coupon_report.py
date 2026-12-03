# -*- coding: utf-8 -*-
# 作業編號：HW11
# 姓名：黃麒紘
# 學號：D1343867

student_id = input("請輸入完整學號：").strip().upper()
tail = student_id[-3:]
S = int(tail)
print("學號：", student_id)
print("學號末三碼：", tail, "資料參數 S：", S)

# 第三題：折扣碼轉換報表
records = [
    {"id": f"{student_id}-R1", "visits": 40+S, "raw_orders": str(4+S%3)},
    {"id": f"{student_id}-R2", "visits": 20+S, "raw_orders": "0"},
    {"id": f"{student_id}-R3", "visits": 30+S, "raw_orders": ""},
    {"id": f"{student_id}-R4", "visits": 10+S, "raw_orders": None},
    {"id": f"{student_id}-R5", "visits": 10+S, "raw_orders": "-1"},
    {"id": f"{student_id}-R6", "visits": 2, "raw_orders": "3"},
    {"id": f"{student_id}-R7", "visits": 0, "raw_orders": "0"},
    {"id": f"{student_id}-R8", "visits": 10+S, "raw_orders": "2.5"},
    {"id": f"{student_id}-R9", "visits": 10+S, "raw_orders": str(2+S%2)},
]
print("\n原始資料：")
for record in records:
    print(record)

for test_name in ["測試一", "測試二"]:
    if test_name == "測試二":
        records[5]["visits"] = 3

    print("\n", student_id, test_name, "R6設定：", records[5])
    counts = {"有效": 0, "缺漏": 0, "格式錯誤": 0, "範圍錯誤": 0}
    total_visits = 0
    total_orders = 0

    for record in records:
        raw_orders = record["raw_orders"]
        visits = record["visits"]
        if raw_orders is None:
            status = "缺漏"
            counts[status] += 1
            print(record["id"], status)
        else:
            try:
                orders = int(raw_orders)
                if orders < 0 or orders > visits:
                    status = "範圍錯誤"
                    counts[status] += 1
                    print(record["id"], status)
                else:
                    status = "有效"
                    counts[status] += 1
                    total_visits += visits
                    total_orders += orders
                    if visits == 0:
                        rate = None
                    else:
                        rate = orders / visits
                    print(record["id"], status, "兌換次數:", orders, "單筆轉換率:", rate)
            except ValueError:
                status = "格式錯誤"
                counts[status] += 1
                print(record["id"], status)

    if total_visits == 0:
        total_rate = None
    else:
        total_rate = total_orders / total_visits

    print("分類統計：", counts)
    print("有效總人次：", total_visits)
    print("有效總兌換：", total_orders)
    print("加總轉換率：", total_rate)
    print("資料總筆數：", sum(counts.values()))
