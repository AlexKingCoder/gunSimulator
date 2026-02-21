import unittest

from src.gunshop_game import CustomerProfile, load_weapons, recommend_weapon


class MatchingTests(unittest.TestCase):
    def test_recommendation_prefers_affordable_for_novice(self) -> None:
        customer = CustomerProfile(
            name="Test",
            budget=500,
            experience="novice",
            preferred_range="short",
            needs_concealability=4,
            noise_sensitivity=3,
            purpose="defense",
        )
        weapon, score = recommend_weapon(load_weapons(), customer)
        self.assertEqual("Viper Compact", weapon["name"])
        self.assertGreater(score, 0)


if __name__ == "__main__":
    unittest.main()
