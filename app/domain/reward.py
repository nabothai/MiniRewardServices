from dataclasses import dataclass


@dataclass
class RewardAccount:
    user_id: int
    points_balance: int = 0