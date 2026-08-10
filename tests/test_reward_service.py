from app.application.reward_service import RewardService


def test_calculate_points():
    service = RewardService()

    points = service.calculate_points(50)

    assert points == 500

def test_calculate_points_for_100():
    service = RewardService()

    points = service.calculate_points(100)

    assert points == 1000  

import pytest

from app.application.reward_service import RewardService


def test_calculate_points():
    service = RewardService()

    points = service.calculate_points(50)

    assert points == 500


def test_calculate_points_for_100():
    service = RewardService()

    points = service.calculate_points(100)

    assert points == 1000


def test_calculate_points_for_zero():
    service = RewardService()

    with pytest.raises(ValueError, match="Amount must be greater than zero"):
        service.calculate_points(0)