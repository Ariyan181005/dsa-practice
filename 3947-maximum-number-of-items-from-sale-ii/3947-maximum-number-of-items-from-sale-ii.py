from typing import List
class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        n = len(items)
        cheapest = min(price for _, price in items)
        frequency = [0] * (n + 1)
        for factor, _ in items:
            frequency[factor] += 1
        bonus_count = [0] * (n + 1)
        for factor in range(1, n + 1):
            if frequency[factor]:
                bonus_count[factor] = sum(frequency[multiple]for multiple in range(factor, n + 1, factor)) - 1
        answer = 0
        for factor, price in sorted(items, key=lambda item: item[1]):
            if price >= 2 * cheapest or price > budget:
                break
            take = min(bonus_count[factor], budget // price)
            answer += 2 * take
            budget -= price * take
        return answer + budget // cheapest