"""Модуль расчёта стоимости доставки «ЛогистПро»."""

from typing import Any, Optional
import tariffs


def is_valid(data: Any) -> bool:
    if not isinstance(data, dict):
        return False
    if "distance" not in data or "weight" not in data:
        return False
    if data["distance"] < 0 or data["weight"] < 0:
        return False
    if data.get("value", 0) < 0:
        return False
    return True


def distance_cost(km: float) -> float:
    for limit, price in tariffs.DISTANCE_RATES:
        if km <= limit:
            return float(price)
    extra = km - tariffs.DISTANCE_LONG_KM
    return tariffs.DISTANCE_LONG_BASE + extra * tariffs.DISTANCE_LONG_PER_KM


def weight_cost(kg: float) -> float:
    for limit, fee in tariffs.WEIGHT_RATES:
        if kg <= limit:
            return float(fee)
    extra = kg - tariffs.WEIGHT_HEAVY_KG
    return tariffs.WEIGHT_HEAVY_BASE + extra * tariffs.WEIGHT_HEAVY_PER_KG


def delivery_factor(kind: str) -> float:
    return tariffs.TYPE_FACTORS.get(
        kind, tariffs.TYPE_FACTORS[tariffs.DEFAULT_TYPE]
    )


def insurance_cost(value: float) -> float:
    if value <= 0:
        return 0.0
    return min(value * tariffs.INSURANCE_PERCENT, tariffs.INSURANCE_LIMIT)


def calc_delivery(order: dict[str, Any]) -> Optional[float]:
    if not is_valid(order):
        return None

    total = distance_cost(order["distance"]) + weight_cost(order["weight"])
    total *= delivery_factor(order.get("type", tariffs.DEFAULT_TYPE))

    if order.get("fragile") is True:
        total += tariffs.FRAGILE_FEE

    total += insurance_cost(order.get("value", 0))
    total = max(total, tariffs.MIN_PRICE)

    return round(total, 2)


def format_result(cost: Optional[float]) -> str:
    if cost is None:
        return "error: invalid input"
    return f"{cost} rub"


def calculate(order: dict[str, Any]) -> Optional[float]:
    return calc_delivery(order)


if __name__ == "__main__":
    orders = [
        {"distance": 5, "weight": 0.5, "type": "standard"},
        {"distance": 25, "weight": 3, "type": "express"},
        {"distance": 150, "weight": 25, "type": "same_day",
         "fragile": True, "value": 10000},
        {"distance": 10, "weight": 1, "type": "standard"},
        {"distance": 50, "weight": 5, "type": "standard"},
        {"distance": 100, "weight": 20, "type": "standard"},
        {"distance": 0, "weight": 0, "type": "standard"},
    ]
    for o in orders:
        print(o, "->", calc_delivery(o))