"""Lập kế hoạch tiết kiệm góp tăng dần cho tính năng "Heo đất" của ví MoMo."""


def money(amount):
    """Có sẵn. Số tiền có dấu chấm ngăn cách hàng nghìn, ví dụ 1234567 thành "1.234.567"."""
    if amount < 0:
        return "-" + money(-amount)
    if amount < 1000:
        return str(amount)
    return money(amount // 1000) + "." + str(amount % 1000).zfill(3)


LIMIT_MONTHS = 600


def savings_schedule(balance, goal, monthly, step):
    return savings_recursive(balance, goal, monthly, step, 1)


def savings_recursive(balance, goal, monthly, step, month):
    if balance < 0 or goal <= 0:
        return None

    if balance >= goal:
        return []

    if month > 600:
        return None

    contribution = monthly + (month - 1) * step

    if contribution > 0:
        balance += contribution

    result = savings_recursive(balance, goal, monthly, step, month + 1)

    if result is None:
        return None

    return [(month, balance)] + result


def months_needed(balance, goal, monthly, step):
    schedule = savings_schedule(balance, goal, monthly, step)

    if schedule is None:
        return None

    return len(schedule)


def plan_message(balance, goal, monthly, step):
    if balance < 0 or goal <= 0:
        return "Dữ liệu không hợp lệ."

    if balance >= goal:
        return "Đã đủ mục tiêu."

    schedule = savings_schedule(balance, goal, monthly, step)

    if schedule is None:
        return "Không đạt mục tiêu trong 600 tháng, hãy tăng mức góp."

    month, final_balance = schedule[-1]
    contribution = monthly + (month - 1) * step

    return (
        f"Cần {month} tháng, tháng cuối góp "
        f"{money(max(0, contribution))}, "
        f"số dư {money(final_balance)}."
    )


if __name__ == "__main__":
    print(plan_message(1000000, 5000000, 800000, 0))
    print(plan_message(0, 10000000, 500000, 100000))
    print(savings_schedule(0, 2000000, 500000, 100000))
    print(plan_message(6000000, 5000000, 800000, 0))
    print(plan_message(0, 3000000, -200000, 100000))
    print(plan_message(0, 5000000, 0, 0))
    print(plan_message(0, 500000000, 100000, 0))
    print(plan_message(0, 0, 100000, 0))
