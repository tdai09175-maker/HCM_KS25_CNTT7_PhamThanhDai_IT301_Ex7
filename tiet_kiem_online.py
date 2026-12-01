"""Tính số dư tiết kiệm online tự tái tục trên ví MoMo."""


def balance_after(principal, rate, years):
    # Số dư sau years năm. Mỗi năm: lãi = số dư đầu năm * rate // 100, cộng vào số dư.
    if years == 0:
        return principal 
    # Lấy số dư của năm trước
    previous = balance_after(principal, rate, years - 1)

    # Tính lãi trên số dư năm trước
    interest = previous * rate // 100

    # Cộng lãi vào số dư
    return previous + interest


def history(principal, rate, years):
    # List số dư cuối mỗi năm, từ năm 0 (số tiền gửi ban đầu) đến năm years.
    if years == 0:
        return [principal]
    # lấy lịch sử của năm trước
    history_before = history(principal,rate,years-1)
    # lấy số dư của năm hiện tại
    current_balance = balance_after(principal,rate,years)

    history_before.append(current_balance)
    
    return history_before


if __name__ == "__main__":
    print("Gửi 10.000.000đ, lãi 6%/năm, sau 1 năm:", balance_after(10000000, 6, 1))
    print("Gửi 10.000.000đ, lãi 6%/năm, sau 3 năm:", balance_after(10000000, 6, 3))
    print("Lịch sử 3 năm:", history(10000000, 6, 3))
    print("Rút ngay trong năm đầu (0 năm):", balance_after(10000000, 6, 0))
