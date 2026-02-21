"""Prototype core for a fictional gun-shop recommendation game."""

from __future__ import annotations

import json
import random
from dataclasses import dataclass
from pathlib import Path
from typing import Any


@dataclass
class CustomerProfile:
    name: str
    budget: int
    experience: str
    preferred_range: str
    needs_concealability: int
    noise_sensitivity: int
    purpose: str


DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "weapons.json"


def load_weapons() -> list[dict[str, Any]]:
    with DATA_FILE.open("r", encoding="utf-8") as file:
        return json.load(file)


def generate_customer(seed: int | None = None) -> CustomerProfile:
    rng = random.Random(seed)
    names = ["Alex", "Morgan", "Jules", "Sam", "Riley"]
    experiences = ["novice", "intermediate", "expert"]
    ranges = ["short", "medium", "long"]
    purposes = ["defense", "competition", "collection", "general"]

    return CustomerProfile(
        name=rng.choice(names),
        budget=rng.randint(350, 1300),
        experience=rng.choice(experiences),
        preferred_range=rng.choice(ranges),
        needs_concealability=rng.randint(1, 5),
        noise_sensitivity=rng.randint(1, 5),
        purpose=rng.choice(purposes),
    )


def _experience_complexity_limit(experience: str) -> int:
    return {
        "novice": 2,
        "intermediate": 3,
        "expert": 5,
    }.get(experience, 3)


def score_weapon(weapon: dict[str, Any], customer: CustomerProfile) -> int:
    score = 0

    if weapon["price"] <= customer.budget:
        score += 30
    else:
        score -= min(40, (weapon["price"] - customer.budget) // 20)

    if weapon["range"] == customer.preferred_range:
        score += 20

    conceal_delta = abs(weapon["concealability"] - customer.needs_concealability)
    score += 15 - conceal_delta * 3

    noise_delta = abs(weapon["noise"] - customer.noise_sensitivity)
    score += 10 - noise_delta * 2

    if customer.purpose in weapon["tags"]:
        score += 15

    allowed_complexity = _experience_complexity_limit(customer.experience)
    if weapon["complexity"] <= allowed_complexity:
        score += 10
    else:
        score -= (weapon["complexity"] - allowed_complexity) * 6

    score += weapon["reliability"] * 2

    return score


def recommend_weapon(
    weapons: list[dict[str, Any]], customer: CustomerProfile
) -> tuple[dict[str, Any], int]:
    ranked = sorted(
        ((weapon, score_weapon(weapon, customer)) for weapon in weapons),
        key=lambda item: item[1],
        reverse=True,
    )
    return ranked[0]


def run_demo(seed: int | None = None) -> str:
    weapons = load_weapons()
    customer = generate_customer(seed=seed)
    best_weapon, best_score = recommend_weapon(weapons, customer)

    return (
        f"Cliente: {customer.name} ({customer.experience})\n"
        f"Presupuesto: {customer.budget}\n"
        f"Objetivo: {customer.purpose}\n"
        f"Recomendación: {best_weapon['name']} (score={best_score})"
    )


if __name__ == "__main__":
    print(run_demo())
