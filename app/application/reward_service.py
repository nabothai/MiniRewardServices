class RewardService:

    POINTS_PER_DOLLAR = 10

    def calculate_points(self, amount: float) -> int:
        if amount <= 0:
            raise ValueError("Amount must be greater than zero")

        return int(amount * self.POINTS_PER_DOLLAR)