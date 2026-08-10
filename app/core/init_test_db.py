from app.core.database import Base
from app.core.test_database import test_engine

from app.domain.user import User
from app.domain.reward_transaction import RewardTransaction


def create_test_tables():
    Base.metadata.create_all(bind=test_engine)


if __name__ == "__main__":
    create_test_tables()
    print("TEST DATABASE TABLES CREATED")