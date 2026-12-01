"""Báo cáo khách hàng thân thiết của gian hàng Shopee. Hàm loyal_customers do trợ lý AI viết."""


def loyal_customers(buyers, min_orders):
    """Trả về list mã khách có từ min_orders đơn trở lên, xếp tăng dần theo mã."""
    normalized = []
    for b in buyers:
        normalized.append(b.strip().upper())

    result = []
    for code in normalized:
        if normalized.count(code) >= min_orders and code not in result:
            result.append(code)

    result.sort()
    return result


def loyal_customers_fast(buyers, min_orders):
    if not buyers:
        return []

    normalized = []
    for b in buyers:
        normalized.append(b.strip().upper())

    normalized.sort()

    result = []
    current_code = normalized[0]
    count = 0

    for code in normalized:
        if code == current_code:
            count += 1
        else:
            if count >= min_orders:
                result.append(current_code)
            current_code = code
            count = 1

    if count >= min_orders:
        result.append(current_code)

    return result


if __name__ == "__main__":
    tests = [
        (["KH01", "KH02", "KH01", "KH03", "KH01"], 2),
        (["KH01", "KH02"], 2),
        ([], 2),
        (["KH01", "KH01"], 2),
        (["KH03", "KH01", "kh03 ", "KH02", " kh01", "KH03"], 2),
        (["KH09", "KH02", "KH09", "KH02", "KH09", "KH02"], 2),
        (["KH01", "kh01", "KH01"], 2),
        (["A10", "A2", "A10", "A2", "A10", "A2"], 2),
    ]

    for buyers, min_orders in tests:
        print("Danh sách đơn:", buyers, "| ngưỡng:", min_orders)
        print("  loyal_customers đã sửa:  ", loyal_customers(buyers, min_orders))
        print("  loyal_customers_fast:    ", loyal_customers_fast(buyers, min_orders))
