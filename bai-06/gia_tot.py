def cheapest_k(prices, k):
    # Trả về k giá thấp nhất, tăng dần, cho dải "Giá tốt".
    # Chỉ chạy k lượt Selection sort (không cần xếp hết list): sau k lượt, k giá thấp nhất ở đầu.
    if k <= 0:
        return []

    working_prices = prices[:]
    actual_k = min(k, len(working_prices))

    for i in range(actual_k):
        min_index = i
        for j in range(i + 1, len(working_prices)):
            if working_prices[j] < working_prices[min_index]:
                min_index = j
        working_prices[i], working_prices[min_index] = (
            working_prices[min_index],
            working_prices[i],
        )
    return working_prices[:actual_k]


if __name__ == "__main__":
    prices = [259, 99, 149, 389, 129, 99, 459, 75, 199]
    print("Dải Giá tốt (3 món):", cheapest_k(prices, 3))
    print("Trang gốc vẫn theo thứ tự đăng bán:", prices)
    print("Tắt dải Giá tốt (k = 0):", cheapest_k(prices, 0))
    print("k = -2 do lỗi cấu hình:", cheapest_k(prices, -2))
    print("Shop chỉ có 4 món, xin 10:", cheapest_k([120, 80, 95, 60], 10))
