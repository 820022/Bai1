import time
from li_xi import route_count


def run_tests():
    # Mục 1: Kiểm tra trường hợp cơ sở và số âm
    assert route_count(0) == 1, f"Lỗi cells=0: mong đợi 1, nhận được {route_count(0)}"
    assert route_count(1) == 1, f"Lỗi cells=1: mong đợi 1, nhận được {route_count(1)}"
    assert route_count(-1) == 0, f"Lỗi cells=-1: mong đợi 0, nhận được {route_count(-1)}"
    assert route_count(-10) == 0, f"Lỗi cells=-10: mong đợi 0, nhận được {route_count(-10)}"
    print("[PASS] Mục 1: Trường hợp cơ sở (0, 1) và số âm chính xác.")

    # Mục 2: Kiểm tra các bản đồ nhỏ (2, 3, 4, 5, 10)
    expected_small = {
        2: 2,
        3: 3,
        4: 5,
        5: 8,
        10: 89,
    }
    for cells, expected in expected_small.items():
        actual = route_count(cells)
        assert actual == expected, f"Lỗi cells={cells}: mong đợi {expected}, nhận được {actual}"
    print("[PASS] Mục 2: Các bản đồ nhỏ (2, 3, 4, 5, 10 ô) chính xác.")

    # Mục 3: Kiểm tra bản đồ lớn (40, 80 ô)
    assert route_count(40) == 165580141, f"Lỗi cells=40: nhận được {route_count(40)}"
    assert route_count(80) == 37889062373143906, f"Lỗi cells=80: nhận được {route_count(80)}"
    print("[PASS] Mục 3: Các bản đồ lớn (40, 80 ô) chính xác.")

    # Mục 4: Kiểm tra hiệu năng (bản đồ 80 ô chạy dưới 2 giây)
    start_time = time.perf_counter()
    _ = route_count(80)
    elapsed = time.perf_counter() - start_time
    assert elapsed < 2.0, f"Quá thời gian cho phép: {elapsed:.4f}s >= 2.0s"
    print(f"[PASS] Mục 4: Hiệu năng đạt yêu cầu ({elapsed:.6f} giây < 2 giây).")
    print("\n>>> CHÚC MỪNG! ĐÃ ĐẠT TẤT CẢ 4 MỤC KIỂM TRA! <<<")


if __name__ == "__main__":
    run_tests()
