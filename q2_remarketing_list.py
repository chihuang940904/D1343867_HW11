# -*- coding: utf-8 -*-
# 作業編號：HW11
# 姓名：黃麒紘
# 學號：D1343867

student_id = input("請輸入完整學號：").strip().upper()
tail = student_id[-3:]
S = int(tail)
print("學號：", student_id)
print("學號末三碼：", tail, "資料參數 S：", S)

# 第二題：再行銷邀請名單
BUDGET = 100 + S
candidates = [
    {"id": f"{student_id}-A", "cost": BUDGET//2, "unsubscribed": False},
    {"id": f"{student_id}-A", "cost": BUDGET//2, "unsubscribed": False},
    {"id": f"{student_id}-B", "cost": 1, "unsubscribed": True},
    {"id": f"{student_id}-C", "cost": BUDGET+1, "unsubscribed": False},
    {"id": f"{student_id}-D", "cost": BUDGET-BUDGET//2, "unsubscribed": False},
    {"id": f"{student_id}-E", "cost": 0, "unsubscribed": False},
    {"id": f"{student_id}-F", "cost": 1, "unsubscribed": False},
    {"id": f"{student_id}-G", "cost": 0, "unsubscribed": False},
]
print("\n原始資料：BUDGET =", BUDGET)
for person in candidates:
    print(person)

for test_name, MAX_SENDS in [("測試一", 3), ("測試二", 4)]:
    print("\n", student_id, test_name, "預算 =", BUDGET, "人數上限 =", MAX_SENDS)
    remaining = BUDGET
    sent_ids = []
    i = 0
    checked = 0
    total_spend = 0

    while i < len(candidates):
        if len(sent_ids) >= MAX_SENDS:
            break
        person = candidates[i]
        checked += 1

        if person["id"] in sent_ids:
            status = "重複"
            i += 1
            print(person["id"], status, "剩餘預算:", remaining, "成功人數:", len(sent_ids))
            continue

        if person["unsubscribed"] == True:
            status = "已退訂"
            i += 1
            print(person["id"], status, "剩餘預算:", remaining, "成功人數:", len(sent_ids))
            continue

        if person["cost"] > remaining:
            status = "預算不足"
            i += 1
            print(person["id"], status, "剩餘預算:", remaining, "成功人數:", len(sent_ids))
            continue

        remaining -= person["cost"]
        total_spend += person["cost"]
        sent_ids.append(person["id"])
        status = "已發送"
        i += 1
        print(person["id"], status, "剩餘預算:", remaining, "成功人數:", len(sent_ids))

    print("成功 ID：", sent_ids)
    print("總花費：", total_spend)
    print("剩餘預算：", remaining)
    print("已檢查筆數：", checked)
    print("未檢查筆數：", len(candidates) - checked)
