def total_pages(n_orders, size):
    return (n_orders + size - 1) // size

def get_page(orders, page, size):
    n = len(orders)
    if page < 1 or size <= 0 or page > total_pages(n, size):
        return []
    result = []
    start = n - 1 - (page - 1) * size

    for i in range(start, max(start - size, -1), -1):
        result.append(orders[i])
    return result
