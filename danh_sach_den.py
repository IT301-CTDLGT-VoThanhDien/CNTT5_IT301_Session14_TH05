"""Kiểm tra tài khoản nhận tiền với danh sách cảnh báo lừa đảo của VietinBank."""
import timeit


def make_blacklist():
    """Có sẵn. Danh sách tài khoản cảnh báo mẫu (có số viết kèm dấu cách, dấu gạch)."""
    return ["1903 5566 7788", "0071000123456", "108-869-123-456", "19035566778899", "123456789", "9704 1234 5678"]


def money(amount):
    """Có sẵn. Số tiền có dấu chấm ngăn cách hàng nghìn."""
    return f"{amount:,}".replace(",", ".")


def normalize_account(text):
    """Bỏ dấu cách, dấu gạch; hợp lệ khi gồm 9 đến 14 chữ số."""
    account = text.replace(" ", "").replace("-", "")
    if not (9 <= len(account) <= 14 and account.isascii() and account.isdigit()):
        raise ValueError("Số tài khoản phải gồm 9 đến 14 chữ số")
    return account


def build_index(accounts):
    """Set các số tài khoản đã chuẩn hóa (tạo một lần, tra nhiều lần)."""
    return {normalize_account(account) for account in accounts}


def check_transfer(index, account_text, amount_text):
    """Dòng kết quả kiểm tra một giao dịch."""
    account = normalize_account(account_text)
    amount_text = amount_text.strip()
    # Kiểm tra dạng chữ số trước khi đổi sang số nguyên.
    if not (amount_text.isascii() and amount_text.isdigit()):
        raise ValueError("Số tiền phải là số nguyên từ 10000 trở lên")
    try:
        amount = int(amount_text)
    except ValueError:
        raise ValueError("Số tiền phải là số nguyên từ 10000 trở lên") from None
    if amount < 10000:
        raise ValueError("Số tiền phải là số nguyên từ 10000 trở lên")
    if account in index:
        return f"CHẶN: tài khoản {account} nằm trong danh sách cảnh báo"
    return f"Cho phép chuyển {money(amount)}đ tới {account}"


def add_to_blacklist(index, account_text):
    """Thêm tài khoản cảnh báo; trả số đã chuẩn hóa."""
    account = normalize_account(account_text)
    if account in index:
        raise ValueError("Tài khoản đã có trong danh sách cảnh báo")
    index.add(account)
    return account


def screen_batch(index, batch_text):
    """Kiểm tra một lô số tài khoản cách nhau dấu phẩy; trả (số bị chặn, tổng số, list số bị chặn theo thứ tự)."""
    blocked_accounts = []
    total = 0
    for account_text in batch_text.split(","):
        account = normalize_account(account_text)
        total += 1
        if account in index:
            blocked_accounts.append(account)
    return len(blocked_accounts), total, blocked_accounts


def bench(sizes, queries=2000):
    """Mỗi n: (n, ms tra queries lần bằng `in` trên list, ms tra bằng `in` trên set). Dữ liệu dựng ngoài phần tính giờ."""
    rows = []
    for size in sizes:
        # Dựng cả hai cấu trúc và truy vấn trước khi bật đồng hồ.
        accounts = [str(100000000 + i) for i in range(size)]
        index = set(accounts)
        # Tra số vắng mặt để list luôn phải duyệt hết, so sánh cùng dữ liệu.
        query_accounts = [str(100000000 + size + i) for i in range(queries)]
        context = {"accounts": accounts, "index": index, "query_accounts": query_accounts}
        list_seconds = timeit.timeit(
            "for account in query_accounts: account in accounts",
            globals=context, number=1,
        )
        set_seconds = timeit.timeit(
            "for account in query_accounts: account in index",
            globals=context, number=1,
        )
        rows.append((size, list_seconds * 1000, set_seconds * 1000))
    return rows
