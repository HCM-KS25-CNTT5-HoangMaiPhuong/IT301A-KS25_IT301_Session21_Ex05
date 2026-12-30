def find_two_deposits(amounts, transfer):
    # Duyệt một lượt, nhớ các khoản đã gặp.
    # Trả ((i, j), số khoản đã xét) hoặc (None, số khoản đã xét).
    seen = {}
    for j, amount in enumerate(amounts):
        need = transfer - amount
        # Tra các khoản trước vị trí j để luôn có hai đơn khác nhau.
        if need in seen:
            return (seen[need], j), j + 1
        seen[amount] = j
    return None, len(amounts)


def report(amounts, transfer):
    # Dòng đối soát cho kế toán.
    orders, steps = find_two_deposits(amounts, transfer)
    if orders is None:
        return f"Chuyển khoản {transfer}: không khớp hai đơn nào, xét {steps} khoản"
    i, j = orders
    return f"Chuyển khoản {transfer}: đơn {i} và {j} ({amounts[i]} + {amounts[j]}), xét {steps} khoản"


if __name__ == "__main__":
    amounts = [900, 350, 1250, 600, 350, 800]
    for transfer in [1500, 1600, 700, 1800]:
        print(report(amounts, transfer))
    print(report([], 1500))
